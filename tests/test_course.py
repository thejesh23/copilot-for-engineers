"""The course's own promises: facts with sources, recordings without private paths, quotes that are real."""

import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import freshness  # noqa: E402
import record_session  # noqa: E402
import script_format  # noqa: E402

FACTS = tomllib.loads((ROOT / "course-facts.toml").read_text(encoding="utf-8"))
LESSONS = sorted(p.name for p in (ROOT / "lessons").iterdir() if p.is_dir())


def test_every_fact_names_real_lessons_and_a_source():
    numbers = {name[:2] for name in LESSONS}
    assert len({fact["id"] for fact in FACTS["fact"]}) == len(FACTS["fact"])
    for fact in FACTS["fact"]:
        assert fact["claim"] and fact["page"] and fact["expect"]
        assert set(fact["lessons"]) <= numbers, fact["id"]


def test_the_checked_version_is_the_one_the_course_names():
    version = FACTS["checked_version"]
    assert version in (ROOT / "README.md").read_text(encoding="utf-8")
    assert version in (ROOT / "lessons/20-what-changed/README.md").read_text(encoding="utf-8").splitlines()[0]
    assert version in (ROOT / "CURRICULUM.md").read_text(encoding="utf-8")


def test_freshness_finds_stale_facts_and_newer_releases():
    facts = [{"id": "a", "page": "p", "expect": "still here"}, {"id": "b", "page": "p", "expect": "gone"}]
    assert [f["id"] for f in freshness.stale_facts(facts, {"p": "text that is still here"})] == ["b"]
    changelog = "**2.1.340**\n\nDecember\n\n**2.1.332**\n\nNovember\n\n**2.1.99**\n"
    assert freshness.newer_versions(changelog, "2.1.332") == ["2.1.340"]


def test_recordings_hold_no_private_paths():
    for path in (ROOT / "recordings").glob("*.txt"):
        text = path.read_text(encoding="utf-8")
        assert "/Users/" not in text and "/private/" not in text and "/home/" not in text, path.name
        assert text.startswith("# Recorded with "), path.name


def test_scrub_makes_paths_relative(tmp_path):
    work = tmp_path / "repo" / "practice" / "waybill"
    work.mkdir(parents=True)
    text = f"rootdir: {tmp_path / 'repo'}\nfile {work}/waybill/money.py\n"
    assert record_session.scrub(text, work) == "rootdir: <repo>\nfile waybill/money.py\n"
    owner = f"-rw-r--r--  1 {Path.home().name}  staff  33 LAB.md\n"
    assert Path.home().name not in record_session.scrub(owner, work)


def test_condense_keeps_calls_results_and_text(tmp_path):
    events = [
        {
            "type": "assistant",
            "message": {"content": [{"type": "tool_use", "name": "Bash", "input": {"command": "ls"}}]},
        },
        {"type": "user", "message": {"content": [{"type": "tool_result", "content": "a\nb"}]}},
        {"type": "assistant", "message": {"content": [{"type": "text", "text": "Done."}]}},
    ]
    assert record_session.condense(events, tmp_path) == ["", "⏺ Bash(ls)", "  ⎿ a", "    b", "", "⏺ Done."]


def words(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def test_recorded_scenes_quote_their_recording():
    """A scene with file: recordings/NAME.txt shows only that recording, and "…" marks every cut.

    Everything between two "…" marks has to appear in the recording as one unbroken stretch, so a
    scene can't skip a line, reorder two, or mix in output from somewhere else without saying so.
    """
    checked, problems = 0, []
    for lesson in LESSONS:
        script = script_format.load(ROOT / "lessons" / lesson / "script.md")
        for scene in script.scenes:
            source = scene.fields.get("file", "")
            if not source.startswith("recordings/"):
                continue
            recording = f" {words((ROOT / source).read_text(encoding='utf-8'))} "
            for stretch in "\n".join(scene.code).split("…"):
                if words(stretch):
                    checked += 1
                    if f" {words(stretch)} " not in recording:
                        problems.append(f"{lesson} scene {scene.number} ({source}): {stretch.strip()[:120]}")
    assert not problems, "\n".join(problems)
    assert checked > 100
