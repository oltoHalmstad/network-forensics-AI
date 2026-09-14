# Guided Reader: Applied AI Programming for Network Forensics

**Total study time:** 4 hours. Complete one 60-minute unit at a time. The excerpts below are original summaries; follow the links for authoritative text. Record answers in a reading journal.

## Reading 1 (60 min): Forensic method, provenance, and reproducibility

### Purpose

Connect ordinary programming decisions to the integrity of a forensic process.

### Read (25 min)

NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response* (final, August 2006), Executive Summary and Sections 3.1-3.4: https://doi.org/10.6028/NIST.SP.800-86

The guide presents collection, examination, analysis, and reporting as related activities. For this course, translate them into software responsibilities:

- collection preserves source data and provenance;
- examination uses repeatable parsers and transformations;
- analysis tests explanations against multiple sources;
- reporting separates facts, derived results, interpretation, and limitations.

SP 800-86 is still listed by NIST as final, but it is an older IT-oriented guide, not a comprehensive current legal procedure. Use it as a process anchor and apply local law, policy, and contemporary technical practice.

### Study note (15 min)

A notebook is not automatically reproducible. Hidden state, out-of-order cells, mutable downloads, undocumented filters, environment drift, and copied AI output can make the same file yield a different analysis. A defensible repository therefore records input hashes, versions, seeds, execution order, tests, transformation logic, and the relation between report claims and evidence IDs.

The chain of custody and a machine-learning pipeline answer different questions. Chain-of-custody records concern possession, handling, integrity, and accountability. Pipeline provenance concerns how a result was derived. Both matter; neither substitutes for the other.

### Apply (15 min)

For `data/flows.csv`, sketch:

```text
source file + hash -> schema validation -> day-based split -> preprocessing fit
-> model fit -> predictions -> metrics -> analyst interpretation -> report
```

Mark which nodes are observations, derived artifacts, model outputs, and inferences. Add one integrity check at every arrow.

### Check (5 min)

1. Why should raw evidence remain immutable?
2. What does a random seed fail to capture?
3. Why is a model prediction not a forensic fact?

Expected direction: preservation supports verification; hardware/library/data and nondeterministic operations may still vary; predictions depend on learned patterns, inputs, thresholds, and assumptions.

## Reading 2 (60 min): Datasets, evaluation, and adversarial ML

### Purpose

Recognize how dataset construction and attacker behavior shape model claims.

### Read (25 min)

- NIST AI 100-2e2025, *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations* (final, March 2025), Executive Summary and taxonomy overview: https://doi.org/10.6028/NIST.AI.100-2e2025
- UNB, NSL-KDD dataset page: https://www.unb.ca/cic/datasets/nsl.html
- UNB, CIC-IDS2017 page/catalogue: https://www.unb.ca/cic/datasets/ids-2017.html and https://www.unb.ca/cic/datasets/

NIST AI 100-2e2025 distinguishes intentional adversarial risk from inherent modeling or implementation risk and provides terminology for evasion, poisoning, privacy, and misuse. Record the publication identifier and note that the CSRC page contains a planning note about identified errata; check the official page before research publication.

### Study note (15 min)

Benchmark labels are products of a capture and labeling process. Ask who generated traffic, what attacks were scripted, what features were extracted, whether duplicates or scenario fingerprints exist, and how the class prevalence compares with intended deployment. Older datasets remain useful for learning mechanics and reproducing prior research, but age and representativeness bound the conclusion.

Evaluation should mirror the claim. Random-row splitting estimates performance on similar rows. Time holdout asks about later data. Group holdout asks about unseen hosts, users, captures, or scenarios. External validation asks about another environment. None alone proves evidentiary reliability.

### Apply (15 min)

Create a claim ladder for an NSL-KDD or CIC-IDS2017 experiment:

1. A claim the benchmark can support.
2. A claim requiring temporal validation.
3. A claim requiring another network.
4. A claim no classifier alone can establish.

Then map one plausible evasion and one poisoning threat using NIST terminology. State attacker capability and lifecycle stage instead of merely naming the attack.

### Check (5 min)

Explain why a high F1 score may coexist with poor operational value. Include prevalence, threshold, alert volume, drift, and consequences.

## Reading 3 (60 min): GenAI, agents, and secure development

### Purpose

Treat GenAI-enabled software as a system of models, code, data, tools, identities, and people.

### Read (30 min)

- NIST AI 600-1, *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile* (July 2024), Sections 2-4: https://doi.org/10.6028/NIST.AI.600-1
- NIST SP 800-218A, *Secure Software Development Practices for Generative AI and Dual-Use Foundation Models* (final, July 2024): https://doi.org/10.6028/NIST.SP.800-218A
- OWASP, *Top 10 for LLM Applications 2025*, especially LLM01, LLM02, LLM05, LLM06, and LLM10: https://genai.owasp.org/llm-top-10/
- MITRE ATLAS knowledge base: https://atlas.mitre.org/

NIST's GenAI Profile applies the AI RMF's Govern, Map, Measure, and Manage functions to GenAI risks. NIST's SSDF community profile extends secure-development practices across the model lifecycle. OWASP supplies an application-focused risk list. MITRE ATLAS supplies a living knowledge base of adversary tactics and techniques. They are complementary lenses, not exact control equivalents.

NIST states that AI RMF 1.0 is under revision as of 2026. Cite the version you actually use and check status before a dissertation or deployment decision: https://www.nist.gov/itl/ai-risk-management-framework

### Study note (10 min)

Prompt injection is fundamentally a trust-boundary problem: content and instructions share a channel that the model interprets. Filtering suspicious words may help detect specific cases but does not establish a security boundary. Robust architecture limits what a compromised model can do through narrow tools, least privilege, independent authorization, typed validation, egress control, budgets, logging, and human approval.

Fine-tuning can improve task behavior but does not confer factuality, authorization, or general prompt-injection immunity. Agent security depends at least as much on orchestration and downstream enforcement as on model behavior.

### Apply (15 min)

Complete one row in `templates/threat-model.md` for each:

- indirect prompt injection in a case note;
- a model selecting a generic shell tool;
- an API response containing malicious text;
- a looping agent consuming budget;
- audit logs exposing case data.

For each, name a preventive control, a detective control, and a test.

### Check (5 min)

What security controls still work if the model follows every malicious instruction it sees? Strong answers focus on external enforcement, permissions, mediation, isolation, and approval.

## Reading 4 (60 min): Ethical, legal, social, and sustainable AI

### Purpose

Evaluate not only whether a system works, but for whom, under whose authority, at what cost, and with what route to challenge error.

### Read (25 min)

- Regulation (EU) 2024/1689, Artificial Intelligence Act, official text (13 June 2024; Official Journal 12 July 2024), Articles 1-4 and relevant definitions/recitals: https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- Regulation (EU) 2016/679, General Data Protection Regulation, official text (27 April 2016), principles in Article 5 and research context: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- NIST AI RMF 1.0 overview and Playbook landing page: https://www.nist.gov/itl/ai-risk-management-framework

### Study note (15 min)

Network and forensic data can concern identifiable people even when obvious names are absent. IP addresses, account names, timestamps, device identifiers, and behavioral sequences may link to individuals. Research status does not erase data-protection responsibilities. Apply purpose limitation, minimization, security, retention discipline, role-based access, and institutional review.

The EU AI Act uses risk-based categories and phased obligations. Whether a university project, forensic product, or deployment falls within a category depends on its actual purpose, actors, and use. Do not classify a system from a classroom label alone. AI literacy, documentation, human oversight, transparency, and risk management should be treated as concrete practices, not slogans.

Sustainability includes energy and hardware, but also analyst workload, false-positive burden, accessibility, skills, procurement concentration, and the durability of evidence and software. Compare a smaller model, retrieval, a deterministic rule, and no automation before assuming fine-tuning is justified.

### Apply (15 min)

For a proposed GenAI forensic assistant, write:

- legitimate purpose and legal/policy owner;
- people affected directly and indirectly;
- data categories and minimum necessary context;
- human decision and appeal/contest route;
- two bias or disparate-impact mechanisms;
- compute, cost, and analyst-workload budget;
- retirement and deletion plan.

### Check (5 min)

Write a 100-word decision: deploy, pilot with conditions, redesign, or stop. Cite one technical and one sociotechnical reason.

## Source and status notes

- NIST SP 800-86 is final (August 2006) and foundational, but not a current all-inclusive legal guide.
- NIST AI 100-2e2025 is final (March 2025); consult its official CSRC page for errata.
- NIST AI 600-1 and SP 800-218A were published as final documents in July 2024.
- OWASP's page labels the referenced list as the 2025 Top 10. MITRE ATLAS is a living knowledge base; record access date.
- EU legal scope and application dates require checking the official consolidated text and institutional counsel.
- UNB states that NSL-KDD and CIC data use/redistribution require citation to the dataset and associated paper.

This material is for educational purposes only. Consult the official standards and qualified legal or compliance professionals for authoritative requirements.

