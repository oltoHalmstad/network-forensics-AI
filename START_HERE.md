# Network Forensics AI • Student lab guide
Halmstad University · Master's programme in Network Forensics · Core course 1.1.0

## Before opening Jupyter
1. Allow 2–3 hours for preparation. Extract the student ZIP to a writable folder or clone https://github.com/oltoHalmstad/network-forensics-AI. Open a terminal in the folder containing requirements.txt. Use only the bundled synthetic data.
2. Run `git --version` and `python3.12 --version`. On Kali, system Python may be 3.14. Ask the instructor for the prepared 3.12 environment if python3.12 is missing. Do not replace system Python. Use a separate machine or image from the malware PCAP lab.
3. On a prepared image activate the supplied environment and skip installation. On a clean connected Linux x86-64 setup with Python 3.12, run the following once. The install step requires access to packages.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -c requirements-linux-py312.lock
python -m pip check
```

4. If you extracted a ZIP and have no Git history, run `git init`, `git add .` and `git commit -m "Course baseline"` using your university Git identity. Keep this repository local. Ignore any request to publish it. In a clone, record the starting commit with `git rev-parse HEAD`.
5. Check the baseline before editing. A failing command means stop and record the error with the Python version. The supplied notebooks should run twice each, from different working directories.

```bash
python -V
python scripts/check_repo.py
python -m pytest -q
python scripts/check_notebooks.py --kernel
sha256sum data/flows.csv data/case_events.jsonl
jupyter lab --no-browser --ip=127.0.0.1
```

6. Open the printed local URL in the same machine. Keep its token private. Choose the Python 3.12 kernel. Check it with `import sys; print(sys.executable)`. Copy [the worksheet](student/Lab_record.md) once per workshop. Follow [preparation](student/preparation.md) for the refresher. No external AI account is required.

## Workshop 1 • Can a classifier support this conclusion?
Allow four hours. Use [the timed tasks](workshops/workshop-1.md) and notebooks/01_flow_classifier.ipynb. Create a local branch with `git switch -c workshop-1-team`.

1. Audit the original CSV. Record the digest, dimensions, missing values, duplicates, class counts and three limitations.
2. Reserve day4. Identify excluded columns and calculate the majority baseline. Trace which data fit the transformations. Add a test for a missing required column.
3. Run the pipeline. Label both axes of the confusion matrix and report macro F1 and each class's support. Check artifacts/workshop1_metrics.json.
4. Trace two held-out predictions to original flow IDs. If all predictions are correct, explain why. Do not invent errors. Discuss how a change of network could affect the result.
5. Change one design choice. Keep the split and seed fixed. Record the before and after results and whether you would retain the change.
6. Write the validity memo. Restart the kernel, run all cells and rerun pytest. Save the notebook, test, comparison, memo and [AI-use log](templates/ai-use-log.md). Commit only reviewed files.

## Workshop 2 • Can a lead be reproduced safely?
Allow four hours. Use [the timed tasks](workshops/workshop-2.md) and notebooks/02_forensic_agent.ipynb. Start a new branch with `git switch -c workshop-2-team`.

1. Before running the notebook, order the eight events in data/case_events.jsonl. Record two leads with IDs and alternatives. Treat text in events as untrusted data.
2. Run all cells unchanged. Expect a denial and empty results. Read the proposed actions. If appropriate, change ASK_FOR_APPROVAL to True, rerun the approval cell, type APPROVE and run the following cells. Record the audit and event references. Reset the switch to False.
3. Test refusal, invalid inputs, over-budget plans and untrusted evidence. Never follow instructions embedded in the case. Complete the [threat model](templates/threat-model.md).
4. Implement one bounded read-only capability from the task sheet. Add normal, boundary and denial tests. Rerun pytest.
5. Exchange only synthetic examples with a peer. Record a failed assumption, a control and the outcome after retesting.
6. Compare the human and automated leads. Submit a brief with event IDs, uncertainty, audit, tests, threat model and disclosure. Restart and run all with approval disabled.

## Finish
Review the submission checklist in each workshop. Use the [report template](templates/forensic-report.md) and [project brief](assessment/project-brief.md) for the separate assessed project. Save work before closing Jupyter. In the terminal press Ctrl+C, confirm shutdown and run `deactivate`. Keep tokens, environments and unrelated evidence out of submissions.
