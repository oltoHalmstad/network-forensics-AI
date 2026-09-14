# Student Learning Guide

## The evidence-first workflow

1. Preserve inputs and record provenance.
2. State the question and unit of analysis.
3. Inspect schema, missingness, class balance, time, groups, and duplicates.
4. Create a simple baseline before optimizing.
5. Split data according to the deployment question.
6. Encapsulate transformations in code and tests.
7. Evaluate errors and uncertainty, not just an aggregate score.
8. Treat ML and GenAI outputs as leads.
9. Tie every reported claim to source event IDs or reproducible derived artifacts.
10. Record material AI assistance and human verification.

## The PAIR protocol for GenAI coding

- **P - Problem:** state the task, constraints, input schema, and definition of done.
- **A - Attempt:** make a small attempt or prediction before asking for help.
- **I - Inspect:** review every line, dependency, data flow, and security boundary.
- **R - Run:** execute tests, inspect failures, compare with documentation, and record the result.

Useful prompt pattern:

> Act as a code reviewer. Given this small function, its test, and this traceback, identify the most likely defect. Do not rewrite unrelated code. Explain one proposed change, its assumptions, and a test that could falsify it. Do not infer facts absent from the supplied synthetic data.

Poor prompt pattern:

> Analyze this breach and write the final report.

## Verification ladder

| Output | Minimum independent check |
|---|---|
| Syntax or API suggestion | Run it; check the official library documentation |
| Refactor | Existing tests plus a new behavior-focused test |
| Data transformation | Row counts, invariants, sample inspection, and provenance |
| Metric explanation | Recalculate from the confusion matrix |
| Forensic summary | Trace every claim to event IDs; mark uncertainty |
| Recommended action | Policy/authorization check and human approval |

## Professional reflection

Ask after each task: What did the AI accelerate? What new failure mode did it introduce? What knowledge did I gain rather than outsource? What evidence supports the final decision?

