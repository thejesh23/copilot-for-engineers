"""Lab 18 needs something outside the project folder: the carrier's system, which the MCP server reads."""

import json
from pathlib import Path

SYSTEM = {"this_week": "2026-W49", "basis_points": {"2026-W47": 1250, "2026-W48": 1300, "2026-W49": 1375}}


def setup(work: Path) -> None:
    folder = work.parent / ".carrier-system"
    folder.mkdir(exist_ok=True)
    (folder / "rates.json").write_text(json.dumps(SYSTEM, indent=2) + "\n", encoding="utf-8")
