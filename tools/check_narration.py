"""Find narration clips that sound wrong although their words are right.

Usage::

    uv run python tools/check_narration.py            # every rendered lesson in build/
    uv run python tools/check_narration.py build/05-give-it-a-check

``render_video.py`` transcribes each clip back and rejects dropped words. Two
faults pass that check and are heard at once by a person:

- **A clipped ending.** The voice sometimes stops the audio on the last
  word. The clip ends with almost no silence and runs into the next sentence.
  A good clip has about 0.2 s of quiet at the end; under 0.08 s is clipped.
- **A doubtful transcript**, which the renderer accepted on its last attempt.

Both are listed with the clip's text, so the script can be reworded (end the
sentence on a longer phrase) and the lecture rendered again. A person still
listens to every lecture once before it is uploaded.
"""

from __future__ import annotations

import array
import json
import sys
import wave
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import azure_tts  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
QUIET = 0.01  # -40 dB of full scale
CLIPPED_SECONDS = 0.08


def trailing_silence(wav: Path) -> float:
    """Seconds of quiet at the end of a 16-bit WAV file."""
    with wave.open(str(wav), "rb") as handle:
        if handle.getsampwidth() != 2:
            raise ValueError(f"{wav.name}: expected 16-bit audio")
        rate, channels = handle.getframerate(), handle.getnchannels()
        samples = array.array("h", handle.readframes(handle.getnframes()))
    limit = int(QUIET * 32768)
    last = next((i for i in range(len(samples) - 1, -1, -1) if abs(samples[i]) > limit), -1)
    return (len(samples) - 1 - last) / channels / rate


def problems(lesson: Path) -> list[str]:
    out = []
    check = lesson / "narration-check.json"
    texts = {}
    if check.is_file():
        for clip in json.loads(check.read_text(encoding="utf-8")):
            texts[clip["clip"]] = clip["text"]
            if not azure_tts.acceptable(clip["text"], clip["heard"]):
                out.append(f"{lesson.name}/{clip['clip']}: heard {clip['heard']!r} for {clip['text']!r}")
    for wav in sorted(lesson.glob("scene*.tts.wav")):
        quiet = trailing_silence(wav)
        if quiet < CLIPPED_SECONDS:
            name = wav.name.removesuffix(".tts.wav")
            out.append(f"{lesson.name}/{name}: ends after {quiet:.2f} s of silence: …{texts.get(name, '')[-60:]!r}")
    return out


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    lessons = [Path(a) for a in args] or sorted(p for p in (ROOT / "build").iterdir() if p.is_dir())
    found = [line for lesson in lessons for line in problems(lesson)]
    for line in found:
        print(line)
    print(f"{len(found)} clip(s) to listen to in {len(lessons)} lesson(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
