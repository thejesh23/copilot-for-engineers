"""The narration scan measures the quiet at the end of a clip: too little means a clipped last word."""

import array
import math
import sys
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import check_narration  # noqa: E402

RATE = 24000


def write_clip(path: Path, tone_seconds: float, quiet_seconds: float) -> None:
    tone = [int(12000 * math.sin(2 * math.pi * 220 * i / RATE)) for i in range(int(tone_seconds * RATE))]
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(RATE)
        handle.writeframes(array.array("h", tone + [0] * int(quiet_seconds * RATE)).tobytes())


def test_trailing_silence_is_measured(tmp_path):
    write_clip(tmp_path / "good.wav", 0.5, 0.2)
    write_clip(tmp_path / "clipped.wav", 0.5, 0.03)
    assert abs(check_narration.trailing_silence(tmp_path / "good.wav") - 0.2) < 0.01
    assert check_narration.trailing_silence(tmp_path / "clipped.wav") < check_narration.CLIPPED_SECONDS


def test_a_clipped_clip_is_reported_with_its_text(tmp_path):
    lesson = tmp_path / "05-demo"
    lesson.mkdir()
    write_clip(lesson / "scene01.tts.wav", 0.5, 0.2)
    write_clip(lesson / "scene02-1.tts.wav", 0.5, 0.02)
    clips = [
        {"clip": "scene01", "text": "It reads the brief.", "heard": "it reads the brief"},
        {"clip": "scene02-1", "text": "Click commit changes.", "heard": "click commit changes"},
    ]
    import json

    (lesson / "narration-check.json").write_text(json.dumps(clips), encoding="utf-8")
    found = check_narration.problems(lesson)
    assert len(found) == 1 and "scene02-1" in found[0] and "commit changes" in found[0]
