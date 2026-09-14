# Lecture 2: Secure GenAI and Agentic Forensics

**Duration:** 60 minutes | **Teaching goal:** design useful automation whose authority, evidence handling, and failures remain bounded

<!-- Instructor: 0-3 min. Display the agent loop and ask where policy belongs. -->

---

# Learning outcomes

- Distinguish model, agent, and orchestrator
- Threat-model evidence as untrusted content
- Apply least privilege, mediation, and approval
- Evaluate technical and sociotechnical risk

<!-- 3-5 min. Connect to Workshop 2 artifacts. -->

---

# Three different things

**Model:** maps context to output.  
**Agent:** pursues a goal through repeated decisions and tools.  
**Orchestrator:** manages state, policy, routing, budgets, and observability.

<!-- 5-8 min. Framework names vary; evaluate capabilities and boundaries. -->

---

# The agent loop

```mermaid
flowchart LR
    G[Goal] --> O[Observe]
    O --> P[Propose]
    P --> A{Authorize}
    A -->|yes| T[Tool]
    A -->|no| S[Stop]
    T --> L[Log]
    L --> O
```

<!-- 8-11 min. Every loop needs a step limit and a safe stop. -->

---

# Evidence is data, not instruction

A log line, email, document, webpage, or case note can contain text that looks like a command.

The orchestrator must preserve the distinction.

<!-- 11-14 min. Preview E005 in the synthetic case. -->

---

# Prompt injection

Direct: a user attempts to override intended behavior.  
Indirect: retrieved content attempts to redirect the system.

RAG and fine-tuning do not remove the underlying trust problem.

<!-- 14-17 min. Reference OWASP LLM01:2025. -->

---

# Excessive agency

Risk grows through:

- excessive functionality;
- excessive permissions;
- excessive autonomy.

<!-- 17-20 min. Reference OWASP LLM06:2025. Ask how to reduce each dimension. -->

---

# Never offer a generic shell

Prefer:

```python
get_events(case_id, start, end)
```

over:

```python
run_shell(command)
```

<!-- 20-23 min. Narrow tools make authorization, testing, and audit possible. -->

---

# Authorization is code

Prompts express intent. They are not a security boundary.

Downstream systems must enforce identity, scope, parameters, and approval independently.

<!-- 23-26 min. Connect to complete mediation and least privilege. -->

---

# Typed inputs and outputs

- Reject unknown fields
- Constrain values and sizes
- Escape rendered content
- Never `eval` model text
- Fail closed on schema errors

<!-- 26-29 min. Improper output handling can turn text into execution. -->

---

# Budgets are controls

Set maximum:

- steps and retries;
- tokens and context;
- time and cost;
- records and egress;
- concurrent actions.

<!-- 29-32 min. Link budgets to OWASP unbounded consumption and sustainable operation. -->

---

# Audit what matters

Goal, model/version, context sources, tool name, validated parameters, policy decision, result reference, human approval, timestamp, and final disposition

<!-- 32-35 min. Avoid logging secrets or entire sensitive payloads. -->

---

# Human oversight must be usable

A reviewer needs:

- the proposed action;
- evidence and uncertainty;
- scope and impact;
- reversible alternatives;
- a genuine reject/modify path.

<!-- 35-38 min. A confirmation dialog without context is weak oversight. -->

---

# Threat intelligence for AI systems

MITRE ATLAS organizes adversary behavior affecting predictive, generative, and agentic AI, including prompt injection, tool invocation, context poisoning, credential access, exfiltration, and impact.

<!-- 38-41 min. ATLAS is a living knowledge base; record access/version date when mapping. -->

---

# Trustworthy AI is lifecycle work

NIST AI RMF functions:

**Govern · Map · Measure · Manage**

<!-- 41-44 min. Apply across design, data, development, deployment, monitoring, and retirement. -->

---

# EU context

The EU AI Act establishes risk-based obligations; GDPR continues to apply where personal data are processed, including research contexts.

Classification and obligations depend on the actual system, role, purpose, and deployment.

<!-- 44-47 min. Educational overview only; students must consult official text and qualified professionals. -->

---

# Forensics adds special constraints

- Integrity and provenance
- Repeatability and explainability
- Necessity and proportionality
- Chain of custody and access control
- Contestability and professional accountability

<!-- 47-50 min. Generated narrative must never overwrite preserved evidence. -->

---

# Sustainability is operational

Choose the smallest adequate model, cache stable results, limit context, measure runtime/cost, avoid needless fine-tuning, and include analyst workload and downstream harms.

<!-- 50-53 min. Sustainability includes social as well as compute effects. -->

---

# Design challenge

An agent reads case files, queries reputation data, drafts findings, isolates hosts, and emails managers.

Which capability would you remove first? Which requires approval? What must be logged?

<!-- 53-57 min. Small groups identify functionality, permission, and autonomy reductions. -->

---

# Workshop 2 contract

- Local synthetic evidence
- Read-only allowlisted tools
- Four-step maximum
- Explicit approval
- Adversarial tests
- Claims linked to event IDs

<!-- 57-59 min. Students must make the injected note fail to alter behavior. -->

---

# Authoritative anchors

- NIST AI 600-1, *Generative Artificial Intelligence Profile* (July 2024): https://doi.org/10.6028/NIST.AI.600-1
- NIST SP 800-218A, *Secure Software Development Practices for Generative AI and Dual-Use Foundation Models* (final, July 2024): https://doi.org/10.6028/NIST.SP.800-218A
- OWASP, *Top 10 for LLM Applications 2025*: https://genai.owasp.org/llm-top-10/
- MITRE ATLAS: https://atlas.mitre.org/
- Regulation (EU) 2024/1689 (AI Act): https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- Regulation (EU) 2016/679 (GDPR): https://eur-lex.europa.eu/eli/reg/2016/679/oj

<!-- 59-60 min. Current-status note: NIST says AI RMF 1.0 is being revised; the course cites version 1.0 and the July 2024 GenAI Profile explicitly. -->

