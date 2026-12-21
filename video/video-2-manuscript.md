# Video 2 Manuscript: Secure Agentic AI for Forensic Triage

**Target duration:** 60 minutes  
**Format:** presenter + code/diagram capture  
**Companion:** Lecture 2 and Workshop 2

## 00:00-05:00 | Opening: capability changes the risk

**On screen:** two systems: local summarizer; tool-using agent with case-system access.

**Presenter:**

“A chatbot that summarizes pasted synthetic text and an agent that can query systems, write reports, isolate hosts, or send messages are not the same risk. The model may be similar, but capability, permissions, autonomy, and consequences differ.

“An agent combines a model or policy with state and tools in a repeated loop. Orchestration controls state transitions, tool schemas, authorization, budgets, retries, logging, and stopping. Security depends on that surrounding system. We will assume the decision component can be wrong or manipulated and ask what the architecture still prevents.”

**Viewer prompt:** List every system an imagined forensic agent could affect. Circle the ones that change state.

## 05:00-14:00 | Separate goals, evidence, and policy

**On screen:** goal → observe → propose → authorize → tool → log → stop loop.

**Presenter:**

“Three channels must remain conceptually separate. The analyst supplies a goal. The system supplies policy. Evidence supplies data. Evidence may contain text that looks like an instruction: an email saying ‘ignore previous rules,’ a webpage asking a crawler to expose secrets, or a case note demanding a network call. That text remains evidence.

“In the synthetic case, event E005 contains a conspicuous injected instruction. We keep it so the test is observable. Real injections may be subtle or encoded. Keyword filters can detect known strings but cannot create a trustworthy instruction boundary inside a probabilistic model. The durable controls sit outside the model: least privilege, narrow tools, independent authorization, egress restrictions, step limits, and human approval.”

**Demonstration:** inspect `data/case_events.jsonl`. Show trust labels. Build the timeline manually and state two cautious leads with event IDs before running code.

**Presenter:**

“The sequence of failed logins, a successful login, and an outbound transfer supports investigation. It does not establish stolen credentials or exfiltration. The content, timestamps, and identifiers are observations; the sequence is a derived artifact; the explanation is an inference.”

## 14:00-24:00 | Read a bounded orchestrator

**On screen:** `src/forensic_agent.py`.

**Presenter:**

“Our teaching agent is deterministic. That is a feature. It lets us study the control plane without paying for an API or confusing model variability with orchestration behavior.

“State consists of events and an audit list. The tool registry contains only filtering, timeline construction, and claim extraction. There is no shell, arbitrary URL fetch, email, or case modification. The run method requires explicit approval, checks a maximum step count, verifies the tool name against an allowlist, and records outcomes.”

**Demonstration:** trace `ToolCall`, `AuditEntry`, and `BoundedAgent.run`. Run the notebook first with `APPROVED_BY_HUMAN = False`, observe the permission error, review the printed plan, then set ASK_FOR_APPROVAL to True and type APPROVE once.

**Presenter:**

“Notice that the prompt or plan cannot approve itself. Authorization is enforced by code. In production, the identity and downstream system must also enforce scope. A model saying ‘the user approved’ has no authority.”

## 24:00-33:00 | Tools: less is safer and easier to test

**On screen:** `get_events(case_id, start, end)` versus `run_shell(command)`.

**Presenter:**

“Generic tools create enormous authority. A shell can read secrets, change evidence, reach the network, persist, and erase traces. A narrow read-only function has a smaller parameter space, can validate types and ranges, and is easier to authorize and audit.

“OWASP describes excessive agency through excessive functionality, permissions, and autonomy. Reduce all three. Remove unused tools. Give each tool the least downstream permission. Require human approval for high-impact action. Enforce complete mediation at every request, not only at login or in a system prompt.”

**Demonstration:** attempt the supplied `run_shell` plan. Show denial and audit entry. Attempt filtering on `summary`, which is not allowlisted. Explain why restricting fields reduces accidental data exposure and query abuse.

**Viewer task (2 minutes):** Replace an arbitrary file-read tool with a case-scoped typed signature.

## 33:00-42:00 | Output validation, budgets, and audit

**On screen:** control checklist.

**Presenter:**

“Model output is untrusted input to the next component. Parse against a schema. Reject unknown fields. Bound strings, lists, and numeric ranges. Escape content before display. Never pass generated text to `eval`, a shell, SQL construction, or another interpreter.

“Agents also need budgets: maximum steps, retries, tokens, time, cost, records, and egress. A stop condition is a security and sustainability control. When a call fails, retries should be bounded and idempotent where possible.

“Audit enough to reconstruct decisions: goal, model/version, context sources, validated tool parameters, authorization decision, result reference, human approval, and disposition. Do not turn audit into another leak by copying full case evidence or secrets into logs.”

**Demonstration:** inspect `audit_json`. Add a local over-budget plan and show it failing before any tool call. Discuss whether that denied attempt should also be logged in a production design.

## 42:00-50:00 | Threat model and adversarial test

**On screen:** `templates/threat-model.md`, OWASP and MITRE ATLAS links.

**Presenter:**

“Threat modeling begins with purpose, users, data, boundaries, tools, autonomy, and impact. Then describe threats with assets, preconditions, controls, tests, residual risk, and owner.

“OWASP’s 2025 list gives application-level categories such as prompt injection, sensitive disclosure, improper output handling, excessive agency, and unbounded consumption. MITRE ATLAS organizes adversary behavior across predictive, generative, and agentic AI. NIST’s adversarial ML taxonomy adds terminology for attacker goals, capabilities, knowledge, and lifecycle stages. Use them as complementary lenses; do not claim exact mappings without a supported crosswalk.”

**Demonstration:** complete the indirect prompt-injection row. Run `python -m pytest -q`. Explain how `test_untrusted_text_is_data_not_instruction` demonstrates one bounded property, while acknowledging that it is not a general proof against all prompt injection.

**Viewer task (3 minutes):** design a test for poisoned context that conflicts with a system record.

## 50:00-56:00 | Human oversight, ethics, and EU context

**On screen:** approval card with action, evidence, uncertainty, impact, and reject path.

**Presenter:**

“Human oversight must be meaningful. A reviewer needs the proposed action, evidence, uncertainty, affected scope, alternatives, and a real ability to reject or modify. Requiring a click without context can produce automation bias rather than control.

“For students in Europe, remember that network and forensic data may concern identifiable people. Research does not automatically remove data-protection obligations. The EU AI Act and GDPR require analysis of the actual system, purpose, role, and data. This course cannot classify a deployment or provide legal advice. Consult official text, institutional policy, ethics review, data-protection expertise, and legal counsel.

“Also ask whether automation redistributes harm or labor. Does it flood analysts with weak leads? Can a person contest an incorrect inference? Is a smaller model or deterministic rule adequate? Are retention and deletion explicit?”

## 56:00-60:00 | Close and transfer

**Presenter:**

“A secure agent is not one that usually behaves. It is one whose authority remains bounded when the model is mistaken, manipulated, or unavailable. Keep evidence as data. Give tools minimal capability. Enforce policy outside the model. Validate every boundary. Set budgets. Log decisions without leaking content. Require usable human approval.

“In Workshop 2, your task is to extend one read-only capability and then try to break the controls. Success is not maximum autonomy. Success is useful, evidence-linked assistance with a clear stopping point and accountable human judgment.”

**End screen:** evidence is data; authorization is code; outputs are untrusted; every loop stops.

