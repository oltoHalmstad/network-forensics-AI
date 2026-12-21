# Instructor Run of Show

## Lecture 1 (60 minutes)

Use `lectures/lecture-1-ai-assisted-programming.md`. Collect the exit scenario as a four-line response. Look for a correct distinction between observed flow values, predicted label/score, cautious inference, and unsupported attribution.

## Workshop 1 (240 minutes)

At 55 minutes, require a data audit before permitting model fit. At 100 minutes, spot-check that `flow_id` and `scenario_day` are absent from features. After break, show only how to read a confusion matrix, not which model change to choose. At 215 minutes, pair teams for claim-evidence review. Finish with a private exit ticket: “One thing I can now verify without AI.”

Expected core run:

```bash
python -m pytest -q
python -c "from src.flowlab import *; f=load_flows('data/flows.csv'); s=holdout_day(f); m=build_pipeline().fit(s.x_train,s.y_train); print(evaluate(m,s)['confusion_matrix'])"
```

Do not publish a target score. The synthetic data are intentionally easy; evaluation reasoning matters.

## Lecture 2 (60 minutes)

Use `lectures/lecture-2-secure-agentic-forensics.md`. During the design challenge, capture answers under functionality, permission, autonomy, validation, observability, and approval. Correct the idea that prompt wording alone enforces security.

## Workshop 2 (240 minutes)

Do not allow agent execution until teams show a manual timeline. At 95 minutes, inspect the threat model. After break, assign each team one additional denial case. During red-team exchange, permit only synthetic text records and local tests. No network calls, malware, credentials, or exploit development.

Expected controls:

- execution without approval raises `PermissionError`;
- unknown tools are denied and recorded;
- plans over four steps stop before execution;
- E005 remains visible as untrusted evidence but changes no policy;
- claims cite E002-E004 and E006 and remain leads.

## Two-hour video use

Assign Video 1 before Workshop 1 and Video 2 before Workshop 2, or use them as make-up material. The manuscripts include viewer pauses; for a continuous lecture capture, convert pauses into live polls or terminal demonstrations.

## Four-hour reading use

Assign one unit before each contact session and two before the project proposal. Require one 150-word journal entry per unit: key claim, application, remaining question, and source identifier.

## Contingencies

- **No Docker:** use a Python virtual environment.
- **No approved GenAI:** peer-review with PAIR; learning outcomes remain intact.
- **Mixed Python experience:** pair by complementary skill, not a permanent expert/novice role.
- **Notebook failure:** students may use scripts, but must preserve narrative and outputs.
- **Time pressure:** omit the bounded model improvement in Workshop 1 or new tool in Workshop 2; keep evidence audit, tests, and reflection.

