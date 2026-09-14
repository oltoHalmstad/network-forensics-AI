# Lecture 1: Evidence-Aware AI-Assisted Programming

**Duration:** 60 minutes | **Audience:** Master's Network Forensics | **Teaching goal:** use GenAI to strengthen programming without weakening evidential reasoning

<!-- Instructor: 0-3 min. Ask students to write one task they would delegate to GenAI and one task they would retain. -->

---

# Learning outcomes

- Apply the PAIR protocol to a bounded coding task
- Separate observation, transformation, model output, and inference
- Design leakage-resistant evaluation
- Verify AI-generated code and claims

<!-- 3-5 min. Connect each outcome to Workshop 1 deliverables. -->

---

# The central tension

GenAI can reduce the cost of producing code.

It does not reduce the cost of establishing that the code is correct, secure, reproducible, and fit for a forensic question.

<!-- 5-8 min. Invite one example where fluent output concealed a bad assumption. -->

---

# Four layers of a defensible analysis

1. Preserved evidence
2. Reproducible derived artifacts
3. Model output
4. Analyst inference

Never silently collapse one layer into the next.

<!-- 8-11 min. Walk through a NetFlow row, scaled features, predicted label, and analyst conclusion. -->

---

# Where GenAI helps

- Explain an unfamiliar API or traceback
- Draft focused tests and docstrings
- Generate alternatives for review
- Refactor after behavior is covered
- Critique assumptions and missing cases

<!-- 11-14 min. Emphasize small context, bounded scope, and student ownership. -->

---

# Where GenAI creates risk

- Fabricated APIs, evidence, or citations
- Silent semantic changes
- Secret or evidence disclosure
- Insecure generated code
- Automation bias and deskilling

<!-- 14-17 min. A correct-looking result can be more dangerous than a syntax error. -->

---

# PAIR: a programming habit

**Problem**: define constraints and done.  
**Attempt**: predict or code first.  
**Inspect**: read every dependency and data path.  
**Run**: test, compare, and record.

<!-- 17-20 min. Ask students which stage is easiest to skip under deadline pressure. -->

---

# A bounded request

> Review this 12-line parser and failing test. Identify one likely defect. Preserve the function signature. Explain one change and a test that could falsify your diagnosis.

Inputs + constraint + evidence + verification request

<!-- 20-23 min. Contrast with asking for an entire investigation. -->

---

# Read code as a claim

```python
train = flows[flows.day != "day4"]
test = flows[flows.day == "day4"]
```

Claim: day 4 simulates a future or unseen collection period.

<!-- 23-26 min. Code cannot establish whether that assumption matches deployment; documentation must. -->

---

# Unit of analysis comes first

Is one row a packet, flow, host, session, alert, user-day, or incident?

Random splitting can leak entities, time, scenario templates, or duplicated records across partitions.

<!-- 26-29 min. Have students name a leakage route in CIC-style flows. -->

---

# Baseline before sophistication

- Majority class
- Simple rule
- Logistic regression or small tree
- Operational workload estimate

A complex model must earn its complexity.

<!-- 29-32 min. Accuracy is not a sufficient baseline comparison. -->

---

# Metrics encode consequences

| Error | Operational consequence |
|---|---|
| False positive | Analyst time, disruption, loss of trust |
| False negative | Missed harm, delayed containment, incomplete evidence |

Thresholds are policy choices informed by costs, not universal constants.

<!-- 32-35 min. Tie metrics to the specific use case. -->

---

# Benchmark is not deployment

NSL-KDD reduces issues in an older benchmark; CIC-IDS2017 offers labeled flows and PCAPs. Neither automatically represents today's environment, prevalence, users, or evidence process.

<!-- 35-38 min. Official UNB pages require citation and describe dataset context. -->

---

# Error analysis is the lesson

For each important error:

- inspect the original row;
- identify nearby decision evidence;
- test alternative explanations;
- ask what collection would reduce uncertainty.

<!-- 38-41 min. Students should never invent packet content from flow metadata. -->

---

# Reproducibility stack

Data provenance + immutable raw input + environment + seed + pipeline + tests + commit + report

<!-- 41-44 min. A seed does not make nondeterministic infrastructure fully reproducible; record environment too. -->

---

# AI-use disclosure is method disclosure

Record:

- tool/model/version;
- purpose and data classification;
- what was adopted;
- independent verification;
- student modifications.

<!-- 44-47 min. Disclosure enables evaluation; it is not a confession. -->

---

# Live critique

AI suggestion: "Include `flow_id` so the model can learn recurring attacks."

What could go wrong?

<!-- 47-51 min. Expected: identifier memorization, no causal meaning, leakage, brittle deployment. -->

---

# Exit scenario

A model flags an HTTPS flow as exfiltration with probability 0.94.

Write one observation, one model statement, one permissible analyst inference, and one impermissible conclusion.

<!-- 51-56 min. Pair discussion, then debrief. -->

---

# Prepare for Workshop 1

- Start from the supplied split and baseline
- Improve one thing at a time
- Add a test before refactoring
- Keep an AI-use log
- Report errors and limits

<!-- 56-58 min. Explain team roles: driver, reviewer, evidence custodian; rotate. -->

---

# Authoritative anchors

- NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response* (final, August 2006): https://doi.org/10.6028/NIST.SP.800-86
- NIST AI 100-2e2025, *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations* (final, March 2025): https://doi.org/10.6028/NIST.AI.100-2e2025
- UNB CIC dataset catalogue: https://www.unb.ca/cic/datasets/
- UNB NSL-KDD page: https://www.unb.ca/cic/datasets/nsl.html

<!-- 58-60 min. Note that SP 800-86 remains final but is older; use for foundational process, not as a complete current legal guide. -->

