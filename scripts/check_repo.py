"""Fast structural checks for course maintainers and CI."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parents[1]
REQUIRED = [
    "README.md",
    "course-map.md",
    "student/preparation.md",
    "lectures/lecture-1-ai-assisted-programming.md",
    "lectures/lecture-2-secure-agentic-forensics.md",
    "workshops/workshop-1.md",
    "workshops/workshop-2.md",
    "video/video-1-manuscript.md",
    "video/video-2-manuscript.md",
    "readings/reader.md",
    "assessment/project-brief.md",
    "assessment/rubric.md",
    "notebooks/01_flow_classifier.ipynb",
    "notebooks/02_forensic_agent.ipynb",
]
MARKDOWN_LINK = re.compile(r"\[[^]]+\]\(([^)]+)\)")


def check_required() -> list[str]:
    return [f"missing required file: {name}" for name in REQUIRED if not (ROOT / name).exists()]


def check_notebooks() -> list[str]:
    errors: list[str] = []
    for path in (ROOT / "notebooks").glob("*.ipynb"):
        try:
            notebook = json.loads(path.read_text())
        except json.JSONDecodeError as exc:
            errors.append(f"invalid notebook JSON {path.relative_to(ROOT)}: {exc}")
            continue
        if notebook.get("nbformat") != 4 or not notebook.get("cells"):
            errors.append(f"unexpected notebook structure: {path.relative_to(ROOT)}")
    return errors


def check_internal_links() -> list[str]:
    errors: list[str] = []
    for path in ROOT.rglob("*.md"):
        text = path.read_text()
        for target in MARKDOWN_LINK.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean = target.split("#", 1)[0]
            if clean and not (path.parent / clean).resolve().exists():
                errors.append(f"broken link in {path.relative_to(ROOT)}: {target}")
    return errors


def check_safety_markers() -> list[str]:
    text = "\n".join(path.read_text() for path in ROOT.rglob("*.md"))
    required_phrases = ("synthetic", "human approval", "AI-use")
    return [f"missing course-wide safety marker: {phrase}" for phrase in required_phrases if phrase not in text]


def main() -> int:
    errors = check_required() + check_notebooks() + check_internal_links() + check_safety_markers()
    if errors:
        print("Repository check failed:")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print("Repository structure, notebook JSON, internal links, and safety markers: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())

