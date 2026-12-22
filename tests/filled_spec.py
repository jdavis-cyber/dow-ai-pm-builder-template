"""A system spec with every section answered, as Lock 0 expects."""
from pathlib import Path
import re

TEMPLATE = Path(__file__).resolve().parents[1] / "orchestration/system-spec-template.md"
ANSWERS = {
    "Purpose & Problem Statement": "Records synthetic notes for a fixture.",
    "Target Users & Permissions": "- `Operator`: can read and write notes.",
    "Architecture Diagram / Boundaries": "```mermaid\nflowchart LR\n  A[Browser] --> B[API]\n```",
    "Database Schema (DBE)": "N/A — the fixture stores plain files.",
    "API Endpoints (BE)": "- `GET /notes/[id]` returns one note.",
    "Component Interfaces (FE)": "N/A — the fixture has no user interface.",
}


def filled_spec() -> str:
    text = TEMPLATE.read_text(encoding="utf-8").replace("[Draft / Validated]", "Validated")
    text = re.sub(r"(?<![!])\[[^\]]+\](?!\()", "synthetic value", text)
    for heading, answer in ANSWERS.items():
        assert f"### {heading}\n" in text, heading
        text = text.replace(f"### {heading}\n", f"### {heading}\n\n{answer}\n")
    return text
