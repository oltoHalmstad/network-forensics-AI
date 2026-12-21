# Instructor Guide

## Purpose and positioning

This module develops programming judgment, applied AI competence, and defensible forensic reasoning. It is not an LLM product tutorial. Students learn transferable habits: problem decomposition, tests, provenance, evaluation design, tool boundaries, human oversight, and disclosure.

## Assumed delivery

- Two 60-minute lectures
- Two four-hour workshops, ideally one week apart
- Two 60-minute videos for preparation/review
- Four hours of guided reading
- A 20-30 hour individual or pair project
- Teams of 2-3 during workshops; individual accountability through exit tickets and AI-use logs

Students have basic Python and supervised-ML familiarity. Docker is optional for the core labs. The optional LoRA extension is outside the eight workshop hours and requires prior approval of model, data, licence, privacy, and compute plan.

## Before the course

1. Clone the repository into the learning platform and pin a release tag.
2. Run `python scripts/check_repo.py` and `python -m pytest -q` on the supported student platforms.
3. Decide which GenAI services are institutionally approved and publish data-handling rules.
4. Decide whether GenAI use is required, optional, or replaced by peer review. The core outcomes do not depend on external access.
5. Confirm local policy on plagiarism, authorship, data protection, and research ethics.
6. Review accessibility needs and provide notebook HTML/PDF exports if required by the platform.
7. Use fresh unseen cases for assessment. Historical solutions were public. Keep new marking notes in the private staff repository.

## Facilitation model

Rotate three roles every 30-40 minutes:

- **Driver:** types and narrates decisions.
- **Reviewer:** reads code, predicts tests, and challenges assumptions.
- **Evidence custodian:** protects source data, tracks provenance, and checks claims against records.

Ask “What evidence would change your mind?” more often than “What score did you get?” During AI interactions, require the student to state a prediction before seeing output.

## AI-use policy baseline

Permitted: synthetic/public course data; bounded explanation, test drafting, code review, and refactoring; documented use; independent verification.

Not permitted: uploading real case evidence, personal data, credentials, malware, non-public indicators, assessment solutions, or proprietary code to unapproved services; representing generated output as source evidence; allowing a model to authorize actions; concealing material assistance.

Adapt this baseline to institutional rules. Offer an equivalent peer-review path so access, cost, or disability accommodations do not determine attainment.

## Assessment model

| Component | Weight | Evidence |
|---|---:|---|
| Participation and professional practice | 15% | role rotation, preparation, safe conduct, AI-use log |
| Workshop deliverables | 35% | notebooks, scripts, tests, threat model, briefs |
| Project | 40% | repository, reproducible analysis, report, demo |
| Discussions and oral defense | 10% | reading contributions, peer review, defense |

Use [`assessment/rubric.md`](../assessment/rubric.md). A critical safety or integrity breach may require resubmission regardless of aggregate score: unauthorized data disclosure, live-target testing, concealed fabrication, credential inclusion, or deliberate evidence modification.

## Feedback strategy

Give feedback in this order:

1. Scope, authorization, and evidence integrity
2. Claim-to-evidence alignment
3. Reproducibility and tests
4. Evaluation design and error reasoning
5. Code quality and maintainability
6. Communication and AI-use transparency

Avoid rewarding a more complex model unless it answers a justified question better.

## Common misconceptions and responses

| Misconception | Teaching response |
|---|---|
| “The CSV label is ground truth.” | Ask who labeled it, from what evidence, and for which purpose. |
| “A high score means forensic validity.” | Require external/temporal validation and a claim ladder. |
| “RAG or fine-tuning fixes hallucination and injection.” | Separate behavior improvement from trust and authorization boundaries. |
| “The system prompt is a security boundary.” | Demonstrate downstream code enforcement and denied tools. |
| “Human in the loop means safe.” | Inspect information, timing, authority, and workload at the approval point. |
| “Disclosing AI use is enough.” | Require independent tests and responsibility for every claim. |
| “Public IP-like data are harmless.” | Teach linkage, context, minimization, and documentation ranges. |
| “More compute is better research.” | Require a baseline, resource budget, and marginal-benefit argument. |

## Workshop 1 debrief prompts

- Which assumption had the greatest influence on the metric?
- What would change with real prevalence and unseen services?
- Which errors need packet, endpoint, identity, or temporal context?
- What did the GenAI interaction teach that the student can now reproduce unaided?

## Workshop 2 debrief prompts

- Which control remains effective under total model compromise?
- What useful capability did least privilege remove?
- Is the approval point early enough and informed enough?
- What appears in audit logs, and could the logs create a second privacy risk?

## Research and legal note

Use NIST SP 800-86 as a foundational forensic-process source while acknowledging its 2006 publication date. The NIST AI RMF site says version 1.0 is under revision; always identify the cited version. Check living OWASP and MITRE ATLAS resources immediately before delivery. For EU legal questions, consult the official consolidated texts, institutional data-protection officer, ethics process, and qualified counsel.

This material is for educational purposes only. Consult the official standards and qualified legal or compliance professionals for authoritative requirements.

