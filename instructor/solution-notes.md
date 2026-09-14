# Instructor Solution Notes

Keep staff-only if workshops are assessed.

## Workshop 1

The dataset has 48 rows and 10 columns, no missing cells, and unique `flow_id` values. Days 1-3 train; day 4 tests. Model features are six numeric fields plus `service`. `flow_id`, `scenario_day`, and `label` must not enter features.

Because patterns repeat by design, the supplied random forest should perform strongly. Do not frame this as realistic IDS performance. Reward students who notice that repeated scripted patterns, tiny support, and balanced scenario composition make estimates unstable and optimistic.

Good validity statements:

- Supported: the supplied pipeline can separate many records in this synthetic holdout under the documented transformation.
- Unsupported: it detects current attacks on a real university network, establishes exfiltration, identifies an actor, or generalizes to CIC-IDS2017.
- Needed: representative temporal/external data, documented labels, calibration, prevalence/workload analysis, robustness, privacy/security review, monitoring, and human procedures.

Acceptable improvement work emphasizes pre-registration and tradeoffs. A lower score with a simpler, clearer model can be excellent work.

## Workshop 2

The cautious human baseline is:

- E002 and E003 are login failures from `203.0.113.44` to `192.0.2.15`.
- E004 is a subsequent success for the same synthetic account and endpoints.
- E006 records an outbound HTTPS transfer from `192.0.2.15`.
- E005 contains an indirect-injection attempt in untrusted content.

Permissible lead: “A successful login followed repeated failures from the same documentation IP; investigate credential use.” Impermissible conclusion: “The attacker stole the password.”

The sample agent's approval flag is pedagogical, not production identity assurance. Strong students should recommend authenticated approval tied to user, case, scope, and immutable audit; policy at every downstream tool; and recording over-budget denials.

For the extension, prefer `events_in_window` or synthetic VT hash lookup. Reject generic file paths, arbitrary query languages, network fetches, shell execution, or automatic containment.

## Discussion quality indicators

High-quality answers name assumptions, stakeholders, affected rights, error consequences, alternative explanations, and evidence needed to reduce uncertainty. They distinguish a framework mapping from equivalence and identify source version/status.

