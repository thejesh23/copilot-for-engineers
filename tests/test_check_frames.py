"""The frame scan that catches Chrome's white rectangle: two uploaded lectures had one."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import check_frames  # noqa: E402

DARK, WHITE, ALMOST = bytes([13, 27, 42]), b"\xff\xff\xff", bytes([255, 255, 254])


def frame(width: int, height: int, block: tuple[int, int, int, int] | None = None, colour: bytes = WHITE) -> bytes:
    """A dark frame, with a rectangle (x, y, w, h) of one colour painted into it."""
    rows = []
    for y in range(height):
        row = [DARK] * width
        if block and block[1] <= y < block[1] + block[3]:
            row[block[0] : block[0] + block[2]] = [colour] * block[2]
        rows.append(b"".join(row))
    return b"".join(rows)


def test_a_clean_frame_has_no_block():
    assert check_frames.white_block(400, frame(400, 60)) is None


def test_the_rectangle_is_found_with_its_place_and_height():
    assert check_frames.white_block(400, frame(400, 60, (150, 40, 254, 20))) == (150, 40, 20)


def test_white_text_is_not_a_block():
    assert check_frames.white_block(400, frame(400, 60, (10, 5, 40, 30))) is None


def test_a_run_is_not_joined_across_two_rows():
    pixels = frame(100, 2, (40, 0, 60, 1))[: 100 * 3] + frame(100, 1, (0, 0, 60, 1))
    assert check_frames.white_block(100, pixels) is None


def test_only_pure_white_counts():
    assert check_frames.white_block(400, frame(400, 60, (150, 40, 254, 20), ALMOST)) is None
