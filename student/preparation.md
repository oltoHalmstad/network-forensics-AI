# Student Preparation

Complete this before Lecture 1. Estimated time: 2-3 hours.

## 1. Check prerequisites (20 minutes)

You should be able to read a CSV with pandas, define and call a function, interpret a traceback, create a Git commit, and explain training/test data in broad terms. You do not need deep-learning experience.

Self-check:

```python
import pandas as pd

flows = pd.read_csv("data/flows.csv")
print(flows.groupby("label")["flow_id"].count())
```

Write down what one row represents, which field is the target, and which fields should not be model features.

## 2. Install and verify (40 minutes)

Required: Python 3.12 (tested reference version), Jupyter Notebook or JupyterLab, and Git. Docker is recommended for a consistent environment and required only for the optional fine-tuning extension.

Native installation:

```bash
python --version
git --version
python -m venv .venv
source .venv/bin/activate                 # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pytest -q
```

Docker installation:

```bash
docker --version
docker compose version
docker compose up --build lab
```

Use the generated localhost URL from the terminal. The Linux x86-64 image runs as a non-root user and saves edits in a named volume. Download your work before changing versions. Stop with `docker compose down`. The optional LoRA image checks CPU packages offline after the build. No model is downloaded.

Expected: all tests pass. Record platform and versions in your lab notebook.

## 3. Python refresher (35 minutes)

In a scratch notebook:

1. Load `data/flows.csv`.
2. Assert that `flow_id` is unique.
3. Calculate the class distribution as counts and proportions.
4. Write `select_day(frame, day)` with a docstring and type hints.
5. Write one normal-path test and one failure-path test.

Do not ask GenAI for the complete answer. First write a prediction and an attempt. Then ask for an explanation of one error or a review of a small function. Verify the suggestion locally.

## 4. ML refresher (30 minutes)

Be ready to explain:

- features, labels, training, validation, and held-out testing;
- precision, recall, F1, false positive, and false negative;
- class imbalance and why accuracy can conceal failure;
- overfitting, data leakage, and distribution shift;
- why a model score is not itself forensic evidence.

Diagnostic question: a detector has 99.9% accuracy on traffic where 99.9% of flows are benign. What must you inspect before calling it useful?

## 5. Agentic AI and orchestration primer (30 minutes)

Read this conceptual loop:

```text
goal -> observe state -> propose action -> authorize -> execute narrow tool
     -> record result -> decide whether to stop -> human review
```

An agent is more than a chatbot. It joins a model or policy to state, tools, and a loop. Orchestration governs which tools exist, their schemas and permissions, state transitions, budgets, retries, approval gates, logs, and stopping conditions.

Prepare a threat sketch: what changes when a summarizer can only read a local event file versus when it can also run shell commands, browse arbitrary URLs, send email, and modify a case system?

## 6. Data and AI-use agreement (20 minutes)

Read [`templates/ai-use-log.md`](../templates/ai-use-log.md). Bring one approved GenAI tool name and its institutional data classification rules, or plan to use the no-API path. Never submit real evidence, personal data, credentials, internal IP addresses, or confidential source code to an unapproved service.

## Bring to class

- A working clone and passing `python -m pytest -q` result.
- Your Python and ML self-check notes.
- One question about AI-assisted programming.
- One proposed control for an agentic forensic workflow.

