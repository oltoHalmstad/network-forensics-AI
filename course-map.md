# Course Map

## Audience, level, and assumptions

**Audience:** Master's students in Network Forensics.  
**Level:** Intermediate, with scaffolding for uneven programming experience.  
**Prerequisites:** basic Python; Git basics; familiarity with supervised learning; introductory understanding of agents as model-plus-tools-plus-control-loop systems.  
**Delivery:** two 60-minute lectures, two four-hour workshops, two hours of video, four hours of readings, and a project.

## Learning objectives

By the end, students can:

1. Design a reproducible Python workflow that preserves data provenance and separates evidence, derived features, model output, and analyst conclusions.
2. Use GenAI to explain, draft, test, and refactor code while independently verifying behavior with documentation, tests, and source evidence.
3. Train and evaluate a supervised network-flow classifier without relying on accuracy alone or leaking information across train/test boundaries.
4. Explain why benchmark performance does not establish operational or forensic validity.
5. Implement a small agentic workflow with typed tools, least privilege, bounded iterations, logging, and human approval.
6. Identify prompt injection, sensitive-data disclosure, poisoned context, improper output handling, excessive agency, and unbounded consumption.
7. Produce a transparent report that distinguishes observations, transformations, inferences, uncertainty, and AI assistance.
8. Evaluate an applied-AI forensic proposal through technical, ethical, legal, social, and sustainability lenses.

## Alignment

| Objective | Instruction | Practice | Evidence of learning |
|---|---|---|---|
| 1, 2 | Lecture 1; Video 1 | Workshop 1 checkpoints | Notebook, tests, AI-use log |
| 3, 4 | Lecture 1; Reading 2 | Flow classification lab | Evaluation memo and error analysis |
| 5, 6 | Lecture 2; Video 2 | Agent orchestration lab | Threat model, audit trace, adversarial tests |
| 7 | Both lectures | Both workshops | Forensic report with claim-evidence table |
| 8 | Readings 3-4 | Project review discussion | Impact statement and project rubric |

## Sequence

```mermaid
flowchart LR
    P[Preparation] --> L1[Lecture 1: Evidence-aware AI coding]
    L1 --> W1[Workshop 1: Network-flow ML]
    W1 --> R[Guided readings]
    R --> L2[Lecture 2: Secure agentic forensics]
    L2 --> W2[Workshop 2: Bounded triage agent]
    W2 --> PR[Applied project]
    PR --> D[Notebook + scripts + report + discussion]
```

## Terminology contract

- **Observation:** a value directly present in preserved input data.
- **Derived artifact:** a reproducible transformation of observations.
- **Model output:** a score, label, summary, or proposed action produced by an ML/GenAI component.
- **Analyst inference:** a reasoned claim that cites observations and acknowledges alternatives.
- **Agent:** a software system in which a model or policy selects actions or tools in a loop toward a goal.
- **Orchestration:** control of state, tool invocation, routing, stopping, error handling, authorization, and observability.
- **Ground truth:** labels supported by a documented labeling process; never assumed merely because a CSV contains a `label` column.

## Teaching philosophy

Programming competence grows when students must predict behavior, read errors, test small units, inspect data, and justify decisions. GenAI is used as a fallible collaborator: students request bounded help, preserve useful prompts, verify output, and document substantive influence. Assessment prioritizes evidence and reasoning over code volume.

