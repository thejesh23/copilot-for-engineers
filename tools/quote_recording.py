"""Fill a video script's terminal scenes with lines from the recording they name.

Usage::

    uv run python tools/quote_recording.py lessons/05-give-it-a-check/script.md

In a scene that has ``file: recordings/NAME.txt``, a line of the code block
that reads ``@12-15`` (or ``@40``) is replaced by those lines of the
recording, word for word. A line longer than the screen is cut and marked
with "…"; ``@12w`` wraps it over several lines instead. When two ranges are not next to each other in the recording, the
last line before the gap gets a "…" too. So a scene can shorten a recording
and cannot reword it; tests/test_course.py checks the result either way.

Run it once after writing a script. The script then holds the real text.
"""

from __future__ import annotations

import re
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIDTH = 92
RANGE = re.compile(r"^@(\d+)(?:-(\d+))?(w?)$")


def cut(line: str) -> str:
    """A line that fits the screen, cut between words (never inside one) and marked when it was cut."""
    if len(line) <= WIDTH:
        return line
    kept = line[: WIDTH - 2]
    if not line[WIDTH - 2].isspace() and " " in kept.strip():
        kept = kept[: kept.rstrip().rfind(" ")]
    return kept.rstrip() + " …"


def expand(text: str) -> str:
    out: list[str] = []
    recording: list[str] = []
    last_end = None
    for line in text.splitlines():
        if line.startswith("## Scene "):
            recording, last_end = [], None
        if line.startswith("file: recordings/"):
            recording = (ROOT / line.removeprefix("file: ").strip()).read_text(encoding="utf-8").splitlines()
        found = RANGE.match(line.strip())
        if not found or not recording:
            out.append(line)
            continue
        start, end = int(found.group(1)), int(found.group(2) or found.group(1))
        if last_end is not None and start != last_end + 1 and out and not out[-1].endswith("…"):
            out[-1] = out[-1] + " …" if len(out[-1]) + 2 <= WIDTH else cut(out[-1] + "  ")
        for row in recording[start - 1 : end]:
            if row.strip().startswith("```"):
                raise SystemExit(f"line {start}-{end}: a Markdown fence would end the scene's code block; leave it out")
            if found.group(3) and len(row) > WIDTH:  # @12w: wrap a long sentence instead of cutting it
                out += textwrap.wrap(row, WIDTH - 4, subsequent_indent="  ", break_long_words=False)
            else:
                out.append(cut(row))
        last_end = end
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    for name in argv if argv is not None else sys.argv[1:]:
        path = Path(name)
        before = path.read_text(encoding="utf-8")
        after = expand(before)
        if after != before:
            path.write_text(after, encoding="utf-8")
            print(f"filled {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
