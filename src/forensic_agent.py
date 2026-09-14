"""A deterministic, bounded orchestration example for forensic triage."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Callable


@dataclass(frozen=True)
class ToolCall:
    name: str
    arguments: dict[str, Any]


@dataclass
class AuditEntry:
    step: int
    tool: str
    arguments: dict[str, Any]
    outcome: str


def load_events(path: str | Path) -> list[dict[str, Any]]:
    events = [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]
    required = {"event_id", "timestamp", "source", "event_type", "summary", "trust"}
    for event in events:
        missing = required.difference(event)
        if missing:
            raise ValueError(f"Event missing fields: {sorted(missing)}")
        datetime.fromisoformat(event["timestamp"].replace("Z", "+00:00"))
    return events


def filter_events(events: list[dict[str, Any]], field: str, value: str) -> list[dict[str, Any]]:
    allowed_fields = {"event_id", "source", "event_type", "src_ip", "dst_ip", "trust"}
    if field not in allowed_fields:
        raise ValueError(f"Filtering by {field!r} is not allowed")
    return [event for event in events if event.get(field) == value]


def build_timeline(events: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(events, key=lambda event: event["timestamp"])


def extract_claims(events: list[dict[str, Any]]) -> list[dict[str, str]]:
    """Create evidence-linked leads, never final attribution claims."""
    claims: list[dict[str, str]] = []
    failures = [e for e in events if e["event_type"] == "login_failure"]
    success = [e for e in events if e["event_type"] == "login_success"]
    outbound = [e for e in events if e["source"] == "netflow"]
    if failures and success:
        claims.append({
            "claim": "A successful login followed repeated failures from the same documentation IP.",
            "evidence_ids": ",".join([e["event_id"] for e in failures + success]),
            "status": "lead_requires_validation",
        })
    if outbound:
        claims.append({
            "claim": "An outbound transfer is recorded after the successful login.",
            "evidence_ids": ",".join(e["event_id"] for e in outbound),
            "status": "lead_requires_validation",
        })
    return claims


class BoundedAgent:
    """Execute a pre-approved plan through narrow tools with full audit logging."""

    def __init__(self, events: list[dict[str, Any]], max_steps: int = 4):
        self.events = events
        self.max_steps = max_steps
        self.audit: list[AuditEntry] = []
        self.tools: dict[str, Callable[..., Any]] = {
            "filter_events": lambda **kwargs: filter_events(self.events, **kwargs),
            "build_timeline": lambda **_: build_timeline(self.events),
            "extract_claims": lambda **_: extract_claims(self.events),
        }

    def run(self, plan: list[ToolCall], approved: bool = False) -> list[Any]:
        if not approved:
            raise PermissionError("Human approval is required before tool execution")
        if len(plan) > self.max_steps:
            raise ValueError("Plan exceeds the step budget")
        results: list[Any] = []
        for step, call in enumerate(plan, start=1):
            if call.name not in self.tools:
                self.audit.append(AuditEntry(step, call.name, call.arguments, "denied"))
                raise ValueError(f"Tool {call.name!r} is not allowlisted")
            result = self.tools[call.name](**call.arguments)
            self.audit.append(AuditEntry(step, call.name, call.arguments, f"returned_{len(result)}_items"))
            results.append(result)
        return results

    def audit_json(self) -> str:
        return json.dumps([asdict(entry) for entry in self.audit], indent=2)

