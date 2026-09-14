# Applied Project Brief

## Task

Individually or in pairs, build and evaluate a small applied-AI system for an authorized network-forensics problem. Deliver a GitHub repository that another student can reproduce without private knowledge.

Suitable questions include flow triage, alert prioritization, log clustering, timeline extraction, evidence-quality checks, synthetic VirusTotal metadata enrichment, or a read-only agentic analysis workflow. Offensive targeting, live scanning, malware handling, credential use, public-system interaction, or real victim data are out of scope.

## Required proposal (one page)

- Research/development question and intended user
- Authorization, scope, and non-goals
- Dataset source, licence, unit of analysis, labeling process, and limitations
- Baseline and evaluation design
- AI/GenAI role and why it is needed
- Threat, privacy, ethics, and sustainability considerations
- Planned repository artifacts and team roles

Instructor approval is required before acquiring data or enabling external services.

## Required repository deliverables

1. `README.md` with question, setup, commands, expected runtime, and limitations.
2. Reproducible notebook plus reusable scripts; raw/derived data are separated.
3. Tests for normal, boundary, and failure behavior.
4. Data card and provenance record, including hashes or immutable source identifiers.
5. Baseline, justified split, class/error analysis, and uncertainty discussion.
6. Threat model for any GenAI or agentic component.
7. Evidence-aware report using `templates/forensic-report.md`.
8. Completed AI-use log, including rejected material suggestions.
9. Five-minute demonstration and five-minute oral defense.

Large datasets, models, credentials, or restricted evidence must not be committed. Provide approved acquisition scripts or instructions and checksum/version information.

## Dataset options

- **Bundled synthetic data:** safest for orchestration and methods work.
- **NSL-KDD:** useful for reproducibility and critique of an older benchmark; cite the official UNB page and associated paper.
- **CIC-IDS2017:** labeled flow CSVs or PCAP-derived work; document day/scenario effects and cite the official UNB source.
- **VirusTotal:** use supplied synthetic reports by default. Optional real use is hash-only lookup under institution policy and service terms. Never upload confidential or unknown files.
- **Student-generated synthetic data:** include generator, seed, assumptions, and validation.

## Milestones

| Milestone | Evidence |
|---|---|
| Proposal | Approved question and risk/data plan |
| Design review | Baseline, split, architecture, threat model |
| Reproducibility review | Clean-run instructions and tests |
| Final | Repository, report, demo, oral defense |

## Discussion prompts for the oral defense

- Which single assumption most limits the result?
- Show one test that caught or could catch an AI-generated defect.
- Trace one report claim to source evidence.
- What would make you stop deployment?
- What did you learn to do without GenAI?

