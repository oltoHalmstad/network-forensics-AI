# Applied AI Programming for Network Forensics

A teaching repository for Master's students who want to become better programmers while using generative AI responsibly in cybersecurity and digital-forensics work.

## Course at a glance

| Component | Time | Main outcome |
|---|---:|---|
| Preparation | 2-3 h before class | Verify Python, Git, Jupyter, Docker, ML, and agent concepts |
| Lecture 1 | 60 min | Explain AI-assisted programming, evaluation, and forensic validity |
| Workshop 1 | 4 h | Build, test, and document a network-flow classifier |
| Lecture 2 | 60 min | Threat-model GenAI and agentic forensic systems |
| Workshop 2 | 4 h | Implement a constrained, auditable forensic-triage agent |
| Video 1 + Video 2 | 120 min | Asynchronous explanation and coding demonstrations |
| Guided readings | 4 h | Connect practice to NIST, OWASP, MITRE, EU law, and dataset limits |
| Project | Suggested 20-30 h | Produce a reproducible applied-AI forensic investigation |

## Start here
 
- Begin with the [step-by-step lab guide](START_HERE.md) and [workshop record](student/Lab_record.md).

- Students: [`student/preparation.md`](student/preparation.md), then [`course-map.md`](course-map.md).
- Instructors: [`instructor/guide.md`](instructor/guide.md) and [`instructor/run-of-show.md`](instructor/run-of-show.md).
- Workshop 1: [`workshops/workshop-1.md`](workshops/workshop-1.md).
- Workshop 2: [`workshops/workshop-2.md`](workshops/workshop-2.md).
- Assessment: [`assessment/project-brief.md`](assessment/project-brief.md) and [`assessment/rubric.md`](assessment/rubric.md).
- Sources and version status: [`REFERENCES.md`](REFERENCES.md).

## Version 1.1.0

See the [release notes](CHANGELOG.md). Use Python 3.12. On Linux x86-64, add `-c requirements-linux-py312.lock` to the pip install command for the tested dependency set. Run `python scripts/check_notebooks.py --kernel` to check both notebooks. In Workshop 2, review the plan before enabling ASK_FOR_APPROVAL and entering APPROVE. Default execution displays the denial and leaves the results empty.

The [optional PCAP Lab 3.0 workshop](labs/pcap/README.md) runs separately in an isolated VM. It is outside the core Jupyter container.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate                 # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pytest -q
jupyter lab
```

Or use Docker:

```bash
docker compose up --build lab
```

Use the generated localhost URL from the terminal. The Linux x86-64 image runs as a non-root user and saves edits in a named volume. Download your work before changing versions. Stop with `docker compose down`. The optional LoRA image checks CPU packages offline after the build. No model is downloaded.

The core course does not require an LLM API key.

## Responsible use boundary

Use only authorized, isolated systems and approved data. Do not paste case evidence, personal data, credentials, non-public indicators, or proprietary code into a public GenAI service. Treat every model output as an unverified lead until a human validates it against source evidence. The included "agent" uses deterministic local logic so that students can study orchestration and controls without sending evidence to a third party.

VirusTotal work uses synthetic, VirusTotal-shaped metadata. Students may optionally perform hash-only lookups under their institution's policy and the service terms. Do not upload unknown or confidential files.

## Repository map

```text
assessment/   project brief, rubric, and knowledge checks
data/         synthetic, non-sensitive teaching datasets
docker/       optional local-model/fine-tuning extension
instructor/   public teaching guide and run sheets
lectures/     two Markdown slide decks
notebooks/    student starter notebooks
readings/     four-hour guided reader
src/          reusable, tested Python components
student/      preparation and learning guide
templates/    report, threat model, and AI-use log
tests/        automated checks
video/        two 60-minute recording manuscripts
workshops/    two four-hour practical guides
```

## Dataset policy

The bundled data are synthetic and intentionally small. They resemble common network-flow and forensic metadata fields but are not a repackaging of NSL-KDD, CIC-IDS2017, or VirusTotal data. Optional dataset adapters are a student extension; verify licensing, cite the source, record transformations, and document temporal/label limitations.

## Version and scope

Course version: 1.1.0, 21 December 2026. Designed for a Master's programme in Network Forensics with multidisciplinary technical, scientific, social, and ethical perspectives. Examples are educational, not operational legal or compliance advice.

## Licences

Teaching text and templates: CC BY 4.0. Code: MIT. See [`LICENSE.md`](LICENSE.md).
