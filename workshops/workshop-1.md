# Workshop 1: From Network Flows to Defensible ML

**Duration:** 4 hours including a 15-minute break  
**Mode:** teams of 2-3; rotate driver, reviewer, and evidence custodian  
**Environment:** authorized local clone; bundled synthetic data  
**Outputs:** completed notebook, tests, evaluation memo, AI-use log

## Objectives

Students will create a reproducible supervised-learning pipeline, prevent obvious leakage, interpret class-specific errors, use GenAI through the PAIR protocol, and state what the model does not prove.

## Scenario

The fictional Northbridge University SOC wants a screening model to prioritize network flows for analyst review. Four collection days contain flow summaries labeled by exercise controllers. The labels are scenario annotations. The model is not authorized to block traffic, identify a person, or establish that an attack occurred.

## Run of show

| Time | Activity | Checkpoint |
|---:|---|---|
| 00:00-00:20 | Briefing, roles, environment | `python -m pytest -q` passes |
| 00:20-00:55 | Evidence and data audit | Data card notes |
| 00:55-01:30 | Split, baseline, pipeline | Leakage test |
| 01:30-01:40 | GenAI PAIR micro-exercise | AI-use log row |
| 01:40-01:55 | Break | |
| 01:55-02:35 | Train and evaluate | Confusion matrix |
| 02:35-03:05 | Error and shift analysis | Two error narratives |
| 03:05-03:35 | Improve one bounded component | Before/after result |
| 03:35-03:55 | Forensic validity memo and peer review | Claim-evidence check |
| 03:55-04:00 | Exit ticket and cleanup | Commit hash recorded |

## Lab 1: Environment and evidence audit (55 minutes)

1. Create a branch named `workshop-1-<team>` and record the starting commit.
2. Run `python -m pytest -q` and record Python/package versions.
3. Inspect `data/README.md` and `data/flows.csv` without editing the source file.
4. In `notebooks/01_flow_classifier.ipynb`, identify the unit of analysis, target, identifiers, time/group field, feature meanings, class balance, duplicates, missing values, and implausible values.
5. Calculate a SHA-256 digest of the input file and record it in the notebook.
6. Write three limitations before fitting a model.

Expected observations:

- One row is a synthetic flow summary.
- `flow_id` is an identifier and `scenario_day` is a split/group field; neither belongs in the model.
- The dataset is small and patterned. High performance is expected and must not be generalized.
- `label` describes the fictional scenario class, not a legally or scientifically established fact.

Validation:

```bash
python -c "from src.flowlab import load_flows; print(load_flows('data/flows.csv').shape)"
```

Expected shape: `(48, 10)`.

## Lab 2: Baseline, split, and pipeline (45 minutes)

1. Hold out all of `day4`. Explain which deployment question this approximates.
2. Calculate the majority-class baseline for the test set.
3. Read `src/flowlab.py`. Trace raw columns through preprocessing to the classifier.
4. Confirm preprocessing is fitted only on the training partition.
5. Run the leakage test in `tests/test_flowlab.py`.
6. Add a test that fails when a required input column is absent.

Checkpoint questions:

- What would a random row split estimate instead?
- Could near-identical scenario patterns still make this holdout optimistic?
- Which class has the highest cost of a false negative in this fictional context, and who decides?

## GenAI PAIR micro-exercise (10 minutes)

Choose one real error or one small test-writing task. Before prompting, write your own diagnosis. Give the tool only synthetic code/data. Ask for one bounded change and a falsification test. Then:

1. Inspect every suggested line.
2. Reject invented APIs, hidden data assumptions, and unrelated rewrites.
3. Run the test.
4. Record the interaction in `templates/ai-use-log.md`.
5. Explain what you learned in two sentences.

No approved GenAI service? Exchange code with another team and perform the same review protocol manually.

## Lab 3: Train and evaluate (40 minutes)

1. Fit `build_pipeline(seed=42)` on days 1-3.
2. Generate per-class precision, recall, F1, support, and a labeled confusion matrix.
3. Compare against the majority baseline.
4. Manually recompute precision or recall for one class from the confusion matrix.
5. Identify at least one metric that would matter if the model ranked analyst work rather than issuing a hard label.

Do not claim success solely because a metric is high. The supplied rows are deliberately separable.

## Lab 4: Error and shift analysis (30 minutes)

For two predictions, create a compact record:

| Field | Required content |
|---|---|
| Observation | Values actually present in the row |
| Model output | Predicted label and, if used, score |
| Expected label | Scenario annotation |
| Plausible explanation | At least two alternatives where possible |
| Missing evidence | Packet payload, host log, identity context, baseline, etc. |
| Next action | Authorized collection or analyst check |

Then perturb one feature within a plausible synthetic range and observe whether the prediction changes. This is a sensitivity probe, not an adversarial attack claim.

## Lab 5: One bounded improvement (30 minutes)

Choose exactly one:

- compare a simple decision tree or logistic regression;
- adjust class weighting;
- add a probability/decision-threshold analysis;
- use group cross-validation by scenario day;
- add a schema/invariant test;
- produce a model card section.

Pre-register the expected effect and the metric you will inspect. Record before/after results. Keep the change only if its benefit and tradeoff are supported.

## Lab 6: Forensic validity memo (20 minutes)

Write 350-500 words answering:

1. What can this experiment support?
2. What can it not support?
3. What data and validation would be required before operational use?
4. How did AI assistance affect the work?
5. What privacy, bias, analyst-workload, and sustainability concerns remain?

Peer review: underline every claim that lacks a code output, evidence ID, cited source, or explicit qualification.

## Submission checklist

- [ ] Notebook runs top to bottom from a clean kernel.
- [ ] Source data hash and provenance are recorded.
- [ ] Identifiers and split fields are excluded from features.
- [ ] Baseline and per-class metrics are present.
- [ ] At least one failure-path test was added.
- [ ] Two predictions receive evidence-aware analysis.
- [ ] AI-use log is complete, including rejected output.
- [ ] Memo distinguishes scenario labels, model outputs, and findings.

## Troubleshooting

| Symptom | Check |
|---|---|
| `ModuleNotFoundError: src` | Open the complete course folder and restart the kernel |
| OneHotEncoder fails on a new service | Confirm `handle_unknown="ignore"` |
| Unrealistically perfect score | Check identifiers, duplicates, split design, and synthetic patterns |
| Different result | Confirm seed, package versions, and untouched source data |
| Docker port occupied | Change host side, e.g. `127.0.0.1:8890:8888` |

## Cleanup

Stop Jupyter; run `docker compose down` if used; remove any temporary copies containing unauthorized data; verify `.env` and artifacts are not staged; commit only code, documentation, and permitted synthetic outputs.

## Reflection

- When did GenAI improve your programming knowledge rather than simply output volume?
- Which verification step caught the most consequential assumption?
- Would your split strategy survive a change in network, semester, or attacker behavior?

