# Data Provenance

All files in this directory are synthetic teaching data created for this course. They contain no real victims, credentials, malware, or routable organizational details.

| File | Purpose | Important limitation |
|---|---|---|
| `flows.csv` | Small network-flow classification exercise | Deliberately simplified; labels are scenario annotations, not forensic truth |
| `case_events.jsonl` | Timeline and agent-control exercise | Includes a conspicuous indirect prompt-injection string |
| `vt_reports.json` | Parse VirusTotal-shaped metadata without an API | Not returned by VirusTotal; hashes and verdict counts are fictional |

`192.0.2.0/24`, `198.51.100.0/24`, and `203.0.113.0/24` are documentation address ranges. The data should not be used to claim real-world detector performance.

