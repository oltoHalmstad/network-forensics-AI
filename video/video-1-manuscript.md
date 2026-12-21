# Video 1 Manuscript: Better Programming with GenAI in Network Forensics

**Target duration:** 60 minutes  
**Format:** presenter + terminal/notebook capture  
**Companion:** Lecture 1 and Workshop 1  
**Recording note:** speak deliberately; retain command output long enough to read. The timings include demonstrations and learner pauses.

## 00:00-04:00 | Opening: faster output is not stronger evidence

**On screen:** title, then the four layers: evidence → derived artifact → model output → analyst inference.

**Presenter:**

“Welcome. This session is about becoming a better programmer with generative AI, specifically when the code touches network-forensics questions. We will use AI as a fallible collaborator. It may help us understand an error, propose a test, or compare designs. It does not get to decide what the evidence means.

“Forensic programming has two quality bars. The program must behave as intended, and the analytical claim must be warranted. A parser can run perfectly while answering the wrong question. A classifier can report an excellent score while learning a scenario identifier. A fluent summary can connect events that the source records do not connect. Keep four layers visible: preserved evidence, reproducible derived artifacts, model outputs, and human inference. Our code should make transitions between them inspectable.”

**Prompt to viewer:** Pause and write one programming task you would delegate to GenAI and one conclusion you would never delegate.

## 04:00-12:00 | Inspect before modeling

**On screen:** repository tree, `data/README.md`, then `data/flows.csv`.

**Presenter:**

“Start with provenance. The bundled data are synthetic. That makes them appropriate for a public teaching repository, but not representative of operational performance. One row is a flow summary, not a packet and not an incident. The `label` field is a scenario annotation. Calling it ground truth without qualification would erase how it was created.

“Before loading pandas, I read the data note. Next I calculate a digest, record the file shape, verify identifier uniqueness, inspect missing values, and examine class counts. These are small controls with large value. If the file changes, the digest changes. If a flow identifier is duplicated, a split can place the same logical observation in training and testing. If I misunderstand the unit of analysis, every later metric answers a different question.”

**Demonstration:** run the first two cells in `notebooks/01_flow_classifier.ipynb`. Slowly inspect `audit`. Deliberately change the displayed path to a missing file, read the traceback, then restore it.

**Presenter:**

“A traceback is evidence about program state. Read from the final exception upward: what failed, where in our code, and with what input? Do not paste an entire sensitive notebook into a chatbot. Reduce the problem to the smallest synthetic example that preserves the behavior.”

## 12:00-22:00 | PAIR: a disciplined AI interaction

**On screen:** PAIR acronym and a small failing function/test prepared by the instructor.

**Presenter:**

“PAIR means Problem, Attempt, Inspect, Run. First, state the behavior and constraints. Second, make an attempt or prediction. This activates your own model of the code. Third, inspect the response line by line. Finally, run tests and compare with authoritative documentation.

“Here is a useful request: ‘Review this 12-line function and failing test. Identify one likely defect. Preserve the signature. Explain one change and a test that could falsify the diagnosis.’ It is bounded. It supplies actual evidence. It asks for reasoning and a falsification path.

“Before I ask, my prediction is that the function fitted preprocessing before the split. I write that down. Now I submit only the synthetic function and test to an approved service. I will not submit case evidence, credentials, personal data, internal addresses, or proprietary code.”

**Demonstration:** show a prepared AI response containing one useful suggestion and one invented parameter. Consult the official scikit-learn API page, reject the invented parameter, add the focused test, run it, and enter a row in `templates/ai-use-log.md`.

**Presenter:**

“The valuable outcome is not the generated code. It is the verified understanding: what the function did, why the test failed, and which change fixed that behavior. Record rejected output too. That shows verification rather than passive adoption.”

**Viewer task (2 minutes):** Rewrite an overbroad prompt into a bounded code-review request using PAIR.

## 22:00-32:00 | Split design is claim design

**On screen:** diagram showing random-row, day holdout, group holdout, and external validation.

**Presenter:**

“A split is not housekeeping. It defines the population about which the evaluation speaks. A random row split asks how the model handles similar rows drawn from the same mixture. A day holdout asks about a later or separate collection period. A host or scenario holdout asks about unseen groups. External validation asks about another environment.

“Our helper holds out day four. That choice reduces one simple form of temporal mixing. It does not remove duplicated scenario logic. The synthetic attacks remain deliberately patterned. If performance is perfect, the intellectually honest response is not celebration; it is a search for leakage, shortcuts, and an overly easy benchmark.”

**Demonstration:** open `src/flowlab.py`. Trace `IDENTIFIERS`, `NUMERIC`, and `CATEGORICAL`. Run `test_identifiers_never_enter_feature_frame`. Temporarily add `flow_id` to a local copy of the feature list, discuss why it is semantically wrong, then discard the temporary edit.

**Presenter:**

“Preprocessing belongs inside the pipeline so it is fitted from training data during fit. The test partition must not teach categories, scaling parameters, feature selection, or thresholds. Even an innocent-looking call to `fit_transform` before splitting can leak information.”

## 32:00-43:00 | Baselines and evaluation

**On screen:** majority baseline, classification report, labeled confusion matrix.

**Presenter:**

“A baseline establishes what complexity must beat. Here, the majority-class predictor is simple and weak, but it exposes class imbalance. Read precision as: among items predicted as this class, how many matched the scenario annotation? Read recall as: among items annotated as this class, how many were retrieved? Neither has universal priority. The intended decision and cost of errors determine the balance.

“A forensic triage model usually changes workload. So ask how many alerts per day, which false positives consume analyst time, which false negatives create harm, and how thresholds interact with prevalence. A high benchmark F1 does not answer those operational questions.”

**Demonstration:** fit the supplied pipeline; print the report and confusion matrix. Manually calculate one class recall from the matrix. Compare with the report. Show the exact test rows next to expected and predicted labels.

**Presenter:**

“The expected column is not divine truth. It is the exercise label. The predicted column is not a finding. It is model output. Our analyst task is to inspect disagreement and uncertainty against available observations.”

## 43:00-52:00 | Error and sensitivity analysis

**On screen:** claim-review table from Workshop 1.

**Presenter:**

“Select one correct and one incorrect or fragile prediction. Quote only values actually present. Then offer alternatives. A short, high-byte flow might reflect exfiltration, backup, synchronization, a measurement artifact, or a test generator. Flow metadata cannot reveal packet content that was never collected.

“Now copy one row and vary one feature within a plausible synthetic range. If the prediction flips, record that sensitivity. Do not call it an adversarial example unless you specify an attacker, capability, objective, lifecycle stage, and evidence. NIST’s adversarial ML taxonomy helps us use those terms precisely.”

**Demonstration:** alter `src_bytes` in a copied row; compare prediction and probabilities if available. Restore state by recreating the copy. Write the observation, output, alternatives, missing evidence, and next authorized collection step.

**Viewer task (3 minutes):** Write one permissible inference and one impermissible conclusion for a high-confidence exfiltration label.

## 52:00-58:00 | Reproducibility and professional accountability

**On screen:** provenance checklist and AI-use log.

**Presenter:**

“Reproducibility is a stack: source and digest, environment, transformations, split, seed, model configuration, tests, commit, and report. A seed is necessary but may not cover nondeterministic hardware or changing dependencies. Record versions.

“AI assistance belongs in method disclosure. Identify the tool and version when available, data classification, purpose, whether output was used, how it was verified, and what you changed. You remain responsible for code and conclusions. A good log also reveals where AI improved learning and where it introduced review work.”

**Demonstration:** run `python -m pytest -q`; show a clean notebook restart/run-all; show `git diff` and `git status` without committing secrets or generated caches.

## 58:00-60:00 | Close

**Presenter:**

“The habit to carry forward is simple: define the question, preserve the input, attempt before asking, verify behavior, inspect errors, and qualify the claim. In Workshop 1 you will do exactly that. The strongest submission may not have the fanciest model. It will have the clearest reasoning about what the model can and cannot support.”

**End screen:** PAIR; evidence → artifact → output → inference; next: Workshop 1.

