# Contributing

## Student workflow

1. Create a project branch or approved team directory.
2. Keep raw data immutable and outside Git when licence, size, privacy, or security requires it.
3. Add tests with behavioral changes.
4. Run `python scripts/check_repo.py` and `python -m unittest discover -s tests -v`.
5. Complete the AI-use log and check staged files for secrets.
6. Open a pull request explaining the question, evidence, change, tests, limitations, and reviewer focus.

## Pull-request review

Review authorization and data handling first, then claim-to-evidence alignment, tests/reproducibility, evaluation design, agent boundaries, and code clarity. Do not approve live-target instructions, malware, credentials, private evidence, or unsupported forensic claims.

## Issue template

Include expected behavior, minimal synthetic reproduction, observed result, environment, and security/data classification. Never attach real case material.

