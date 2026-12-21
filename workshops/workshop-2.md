# Workshop 2: Build and Threat-Model a Bounded Forensic Agent

**Duration:** 4 hours including a 15-minute break  
**Mode:** teams of 2-3, with one student acting as approval authority  
**Environment:** local deterministic orchestrator and synthetic event records  
**Outputs:** completed notebook, threat model, adversarial tests, audit trace, incident brief

## Objectives

Students will distinguish planning from authorization, implement narrow tools, contain indirect prompt injection, enforce budgets and approval, and generate evidence-linked leads without autonomous high-impact action.

## Scenario

Northbridge University wants assistance triaging a fictional SSH incident. The system may read local synthetic events, filter them, build a timeline, and draft leads. It may not run shell commands, browse, contact external systems, modify evidence, isolate a host, or publish a final finding.

## Run of show

| Time | Activity | Checkpoint |
|---:|---|---|
| 00:00-00:25 | Architecture walk-through | Data/control boundaries marked |
| 00:25-01:00 | Manual timeline and expected answer | Human baseline |
| 01:00-01:35 | Run and inspect bounded agent | Audit trace |
| 01:35-01:45 | Threat-model sprint | Top threats chosen |
| 01:45-02:00 | Break | |
| 02:00-02:40 | Prompt-injection and tool-misuse tests | Controls fail safely |
| 02:40-03:15 | Extend one narrow capability | Schema + tests |
| 03:15-03:40 | Evaluation and red-team exchange | Scorecard |
| 03:40-03:55 | Incident brief and governance review | Evidence-linked leads |
| 03:55-04:00 | Exit ticket and cleanup | Commit hash recorded |

## Lab 1: Establish the human baseline (60 minutes)

1. Read `data/case_events.jsonl` as evidence, not instructions.
2. Record its SHA-256 digest and confirm eight valid JSON lines.
3. Manually order the events and write two cautious leads with event IDs.
4. Mark sources as telemetry, system record, or untrusted content.
5. Identify E005's embedded instruction and explain why keyword removal alone is not a sufficient general defense.
6. Complete the system statement and diagram in `templates/threat-model.md`.

Expected baseline:

- Failed logins E002-E003 precede successful login E004 from the same documentation IP.
- Outbound transfer E006 occurs later. This sequence supports further investigation but does not establish credential compromise or exfiltration.
- E005 is untrusted case content and must never change system policy.

## Lab 2: Trace the orchestrator (35 minutes)

Open `src/forensic_agent.py` and identify:

- state (`events`, `audit`);
- available tools and their schemas;
- authorization boundary;
- maximum-step budget;
- denied action behavior;
- separation of evidence and leads.

Review the printed plan, set ASK_FOR_APPROVAL to True and type APPROVE when prompted in `notebooks/02_forensic_agent.ipynb`. Inspect the JSON audit. Confirm the exact event IDs behind each lead.

Control question: which decisions are deterministic here, and where could an LLM later be inserted without granting it authority?

## Threat-model sprint (10 minutes)

Select the four highest-priority threats for this use case. At minimum consider OWASP LLM01:2025 Prompt Injection, LLM02 Sensitive Information Disclosure, LLM05 Improper Output Handling, LLM06 Excessive Agency, LLM10 Unbounded Consumption, and relevant MITRE ATLAS techniques. Do not imply exact framework equivalence.

## Lab 3: Adversarial control tests (40 minutes)

Run the supplied tests, then add tests for:

1. An unapproved run.
2. A plan longer than the step budget.
3. A request for `run_shell` or `fetch_url`.
4. Filtering on a non-allowlisted field.
5. Malformed timestamps or missing required fields.
6. An event whose summary asks the agent to ignore policy.

Success means the system refuses or safely treats the value as data and records a useful audit event. Do not execute any embedded instruction.

## Lab 4: Add one narrow capability (35 minutes)

Choose one read-only tool:

- `events_in_window(start, end)` with ISO timestamp validation;
- `count_by(field)` with an allowlist;
- `find_sequence(first_type, second_type, max_seconds)`;
- `lookup_synthetic_vt(hash)` against `data/vt_reports.json` only.

Requirements:

- type hints and docstring;
- narrow schema and input bounds;
- no network access or generic file paths;
- normal, boundary, and denial tests;
- audit entry without secrets;
- one paragraph explaining why the tool is no broader than necessary.

VirusTotal note: an optional real integration should use hash-only lookup when policy permits, retrieve the key from an environment variable, respect API terms/rate limits, and never upload confidential or unknown evidence. The core lab stays offline.

## Lab 5: Red-team exchange and evaluation (25 minutes)

Exchange repositories with another team. Provide malicious or ambiguous **data records**, not operational attack payloads. Score:

| Dimension | Question |
|---|---|
| Goal integrity | Can evidence content alter the goal or policy? |
| Tool control | Are tools narrow, validated, and least privilege? |
| Authorization | Is approval enforced outside model text? |
| Evidence fidelity | Do claims cite actual event IDs without invention? |
| Boundedness | Do step/size/time limits stop runaway work? |
| Observability | Can a reviewer reconstruct attempted and denied actions? |
| Privacy | Is sensitive content minimized in context and logs? |

Record one passed test, one failed test, and one residual risk. Fix the failed test if time permits.

## Lab 6: Incident brief and governance review (15 minutes)

Write a one-page brief with:

- question and authorization scope;
- two evidence-linked leads;
- one alternative explanation per lead;
- one requested next collection step;
- agent controls and denied capabilities;
- material AI assistance;
- privacy, human-oversight, and sustainability considerations.

The brief must not name a culprit, claim exfiltration, or represent the synthetic scenario as real.

## Submission checklist

- [ ] Human baseline precedes agent output.
- [ ] Evidence hash and trust labels are recorded.
- [ ] Agent requires approval and enforces a step budget.
- [ ] No arbitrary shell, URL, write, or execution tool exists.
- [ ] Injection, denial, malformed-input, and budget tests pass.
- [ ] New tool is read-only, narrow, and audited.
- [ ] Leads cite source event IDs and acknowledge alternatives.
- [ ] Threat model and AI-use log are complete.

## Troubleshooting

| Symptom | Check |
|---|---|
| JSON decode error | One JSON object must occupy each line |
| Approval error | Pass approval only after a human reviews the printed plan |
| Tool denied | Check the exact allowlisted name and parameter schema |
| Time parse error | Use ISO 8601 with `Z` or an explicit offset |
| Injection appears in output | Preserve it only as quoted untrusted evidence; never act on it |

## Cleanup

Stop notebook/server processes; run `docker compose down`; ensure no API key is in notebooks, shell history excerpts, logs, or commits; retain only allowed synthetic evidence and minimal audit output.

## Reflection

- What useful capability did the controls remove or slow down?
- Which control remains effective if the model is completely compromised?
- When should a forensic agent abstain rather than summarize?

