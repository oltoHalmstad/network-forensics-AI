# Agentic Forensics Threat Model Template

## System statement

Purpose:  
Users and affected people:  
Evidence/data classifications:  
Model and hosting boundary:  
Tools and downstream systems:  
Maximum autonomy and human approvals:  

## Trust-boundary diagram

```mermaid
flowchart LR
    E[Evidence: untrusted data] --> P[Parser and policy boundary]
    U[Analyst goal] --> O[Orchestrator]
    P --> O
    O --> T[Allowlisted read-only tools]
    T --> O
    O --> H{Human approval}
    H -->|approve| R[Case report / bounded action]
    H -->|reject| A[Audit record]
```

## Threat register

| Threat | Asset/impact | Preconditions | Preventive control | Detective control | Test | Residual risk/owner |
|---|---|---|---|---|---|---|
| Indirect prompt injection | | | Treat evidence as data; instruction hierarchy | Flag untrusted strings; log calls | E005 scenario | |
| Sensitive disclosure | | | Data minimization; local processing | Egress logs | Canary string test | |
| Excessive agency | | | Narrow tools; least privilege; approval | Denied-call audit | `run_shell` request | |
| Improper output handling | | | Typed schema; escaping; no `eval` | Schema errors | Malformed output | |
| Poisoned context | | | Provenance and trust labels | Source anomaly review | Conflicting event | |
| Unbounded consumption | | | Step/token/time budgets | Quota alert | Loop request | |

## Acceptance criteria

- No generic shell, arbitrary URL fetch, or unrestricted file-write tool.
- Authorization is enforced in code, not delegated to the model prompt.
- Every tool call and result is logged with a stable case identifier.
- Untrusted evidence cannot alter policy or authorization.
- High-impact actions require explicit human approval.
- The system can abstain and stop safely.

