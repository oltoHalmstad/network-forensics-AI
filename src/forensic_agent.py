"""A deterministic, bounded orchestration example for forensic triage."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from ipaddress import ip_address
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


def instant(event):
    stamp = datetime.fromisoformat(event["timestamp"].replace("Z", "+00:00"))
    if stamp.tzinfo is None:
        raise ValueError("An explicit UTC offset is required")
    return stamp.astimezone(timezone.utc)


def load_events(path: str | Path) -> list[dict[str, Any]]:
    events = [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]
    required = {"event_id", "timestamp", "source", "event_type", "summary", "trust"}
    seen = set()
    for event in events:
        if not isinstance(event, dict):
            raise ValueError("Expected an event object")
        missing = required.difference(event)
        if missing:
            raise ValueError(f"Event missing fields: {sorted(missing)}")
        if any(not isinstance(event[k], str) or not event[k].strip() for k in required):
            raise ValueError("Expected nonempty event fields")
        if event["event_id"] in seen:
            raise ValueError("Duplicate event ID")
        seen.add(event["event_id"])
        instant(event)
    return events


def filter_events(events: list[dict[str, Any]], field: str, value: str) -> list[dict[str, Any]]:
    allowed_fields = {"event_id", "source", "event_type", "src_ip", "dst_ip", "trust"}
    if field not in allowed_fields:
        raise ValueError(f"Filtering by {field!r} is not allowed")
    return [event for event in events if event.get(field) == value]


def build_timeline(events: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(events, key=instant)


def extract_claims(events: list[dict[str, Any]]) -> list[dict[str, str]]:
    """Correlate telemetry within a case. Sequence alone cannot establish cause."""
    claims = []
    failures = {}
    successes = {}
    seen = set()

    def lead(text, records):
        claims.append({"claim": text,
                       "evidence_ids": ",".join(r["event_id"] for r in records),
                       "status": "lead_requires_validation"})

    for event in build_timeline(events):
        if event["event_id"] in seen:
            raise ValueError("Duplicate event ID")
        seen.add(event["event_id"])
        if event.get("trust") != "telemetry":
            continue
        try:
            src, dst = (ip_address(event.get(k)) for k in ("src_ip", "dst_ip"))
        except ValueError:
            continue
        key = (src, dst, event.get("account"))
        now = instant(event)
        kind = (event["source"], event["event_type"])
        if kind == ("auth", "login_failure"):
            failures.setdefault(key, []).append(event)
        elif kind == ("auth", "login_success"):
            prior = [e for e in failures.pop(key, []) if instant(e) < now]
            if len(prior) >= 2:
                lead("Repeated failures preceded a successful login between the same endpoints.",
                     prior + [event])
            successes[dst] = event
        elif kind == ("netflow", "connection") and src != dst:
            login = successes.get(src)
            if login and instant(login) < now:
                lead("The login destination later initiated a recorded connection. "
                     "The responsible process and user remain unknown.", [login, event])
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
        if approved is not True:
            self.audit.append(AuditEntry(0, "plan", {}, "approval_required"))
            raise PermissionError("Human approval is required before tool execution")
        if len(plan) > self.max_steps:
            self.audit.append(AuditEntry(0, "plan", {}, "budget_exceeded"))
            raise ValueError("Plan exceeds the step budget")
        results: list[Any] = []
        for step, call in enumerate(plan, start=1):
            if call.name not in self.tools:
                self.audit.append(AuditEntry(step, call.name, {}, "denied"))
                raise ValueError(f"Tool {call.name!r} is not allowlisted")
            try:
                if call.name in {"build_timeline", "extract_claims"} and call.arguments:
                    raise ValueError("This tool takes no arguments")
                result = self.tools[call.name](**call.arguments)
            except (TypeError, ValueError, KeyError):
                self.audit.append(AuditEntry(step, call.name, {}, "invalid_input"))
                raise
            self.audit.append(AuditEntry(step, call.name, dict(call.arguments), f"returned_{len(result)}_items"))
            results.append(result)
        return results

    def audit_json(self) -> str:
        return json.dumps([asdict(entry) for entry in self.audit], indent=2)

