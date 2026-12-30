"""Look for a solid block in rendered frames that the page never drew.

Usage::

    uv run tools/check_frames.py            # every lesson in build/
    uv run tools/check_frames.py 04 16      # only these lessons

Headless Chrome sometimes paints a plain white rectangle into a screenshot.
Two lectures were uploaded with one before a reviewer saw it. The pages are
dark, and nothing on them is a long run of pure white, so a row with a
hundred pure white pixels side by side is that fault. ``render_video.py``
takes every screenshot twice for the same reason; this is the second look,
at the files that go into the video.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUN = 100  # pixels of pure white side by side


def decode(png: Path) -> tuple[int, bytes]:
    """The frame's width and its pixels as RGB bytes."""
    width = ["-select_streams", "v:0", "-show_entries", "stream=width", "-of", "csv=p=0"]
    probe = subprocess.run(["ffprobe", "-v", "error", *width, str(png)], capture_output=True, text=True, check=True)
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(png), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True, check=True,
    )  # fmt: skip
    return int(probe.stdout.strip()), raw.stdout


def white_block(width: int, pixels: bytes, run: int = RUN) -> tuple[int, int, int] | None:
    """Where a block of pure white starts and how many rows it covers: (x, y, rows), or None."""
    needle = b"\xff" * (3 * run)
    row_bytes = width * 3
    first, rows = None, 0
    for y in range(len(pixels) // row_bytes):
        at = pixels.find(needle, y * row_bytes, (y + 1) * row_bytes)
        if at == -1:
            continue
        if first is None:
            first = ((at - y * row_bytes) // 3, y)
        rows += 1
    return (*first, rows) if first else None


def scan(lessons: list[str]) -> list[str]:
    found = []
    for folder in sorted((ROOT / "build").glob("[0-9][0-9]-*")):
        if lessons and folder.name[:2] not in lessons:
            continue
        for png in sorted(folder.glob("scene*.png")):
            block = white_block(*decode(png))
            if block:
                x, y, rows = block
                found.append(f"{png.relative_to(ROOT)}: a white block from x={x}, y={y}, {rows} rows high")
    return found


def main(argv: list[str] | None = None) -> int:
    lessons = [name.zfill(2)[:2] for name in (sys.argv[1:] if argv is None else argv)]
    found = scan(lessons)
    for line in found:
        print(line)
    print(f"{len(found)} frame(s) with a white block" if found else "No white blocks.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
