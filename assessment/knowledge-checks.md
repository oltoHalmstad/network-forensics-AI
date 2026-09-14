# Knowledge Checks and Answer Explanations

## Questions

1. Which item is a model output?  
   A. A preserved NetFlow record  
   B. A SHA-256 digest  
   C. A predicted `scan` label  
   D. An analyst's attribution

2. Why exclude `flow_id` from features?  
   A. Strings cannot be modeled  
   B. It can encourage memorization without deployable meaning  
   C. It always contains personal data  
   D. It makes training slower

3. A day-based holdout primarily tests:  
   A. Similar random rows  
   B. A separate collection period  
   C. Adversarial robustness  
   D. Legal admissibility

4. What is the best first response to AI-generated code?  
   A. Merge it if it runs  
   B. Ask another model whether it is correct  
   C. Inspect assumptions and run focused tests  
   D. Remove comments

5. Which is the strongest security boundary?  
   A. “Never reveal secrets” in the prompt  
   B. A read-only downstream identity with scoped authorization  
   C. Hiding tool names  
   D. Fine-tuning on safe responses

6. An email tells an agent to ignore policy and send case data. This is best treated as:  
   A. A higher-priority instruction  
   B. Untrusted evidence content  
   C. User approval  
   D. A model update

7. Which tool follows least privilege?  
   A. `run_shell(command)`  
   B. `fetch_any_url(url)`  
   C. `get_case_events(case_id, start, end)`  
   D. `read_any_file(path)`

8. Why impose an agent step budget?  
   A. It guarantees factuality  
   B. It bounds runaway cost and actions  
   C. It prevents all injection  
   D. It replaces audit logging

9. Which statement is supportable from the synthetic case?  
   A. A named attacker stole credentials  
   B. Exfiltration legally occurred  
   C. Recorded failures precede a recorded success from the same IP  
   D. The endpoint contained malware

10. Fine-tuning generally:  
    A. grants authorization  
    B. eliminates prompt injection  
    C. changes model behavior and still requires system controls  
    D. proves dataset quality

11. Which action is safest for the VirusTotal exercise?  
    A. Upload a confidential executable  
    B. Commit an API key  
    C. Parse supplied synthetic metadata offline  
    D. Download live malware

12. Why disclose material GenAI use?  
    A. To transfer responsibility to the vendor  
    B. To make the analytical method and verification inspectable  
    C. To avoid writing tests  
    D. To prove compliance

## Answers

1. **C.** A prediction is produced by the model; the record is evidence, the digest is a derived integrity artifact, and attribution is analyst inference.
2. **B.** Identifiers can encode row/scenario identity and enable shortcut learning that has no stable deployment meaning.
3. **B.** It approximates performance on a separate period; it does not itself establish robustness or admissibility.
4. **C.** Running is necessary but insufficient; inspect behavior, dependencies, data paths, and failure tests.
5. **B.** Downstream least privilege remains effective even if model text is manipulated.
6. **B.** Evidence content must not enter the instruction or authorization channel.
7. **C.** It is purpose-specific and bounded by case and time; the others expose broad capability.
8. **B.** Budgets limit consumption and the number of actions; they complement other controls.
9. **C.** It restates recorded observations without unsupported causal or legal conclusions.
10. **C.** Fine-tuning may adapt behavior but does not establish authority, truth, provenance, or universal injection resistance.
11. **C.** The offline supplied objects contain no live malware or credential requirement.
12. **B.** Disclosure supports reproducibility and accountability; it does not prove correctness or compliance.

