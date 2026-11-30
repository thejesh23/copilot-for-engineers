"""Every lab's check must fail on the starting state and pass on the reference solution."""

import importlib.util
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import lab  # noqa: E402

NUMBERS = sorted(lab.lab_dirs())


def started(tmp_path: Path, number: str) -> Path:
    work = tmp_path / "waybill"
    shutil.copytree(lab.WORK, work, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", "LAB.md", "lab-*"))
    folder = lab.find(number)
    if (folder / "start").is_dir():
        lab.overlay(folder / "start", work)
    shutil.copyfile(folder / "LAB.md", work / "LAB.md")
    lab.run_setup(folder, work)
    return work


def solve(number: str, work: Path) -> None:
    """Lay the reference solution over the lab, or run its apply.py when files alone can't do it."""
    solution = lab.HELD_OUT / "solutions" / number
    if (solution / "apply.py").is_file():
        spec = importlib.util.spec_from_file_location(f"apply_{number}", solution / "apply.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.apply(work)
    else:
        lab.overlay(solution, work)


@pytest.mark.parametrize("number", NUMBERS)
def test_lab_has_brief_check_and_solution(number):
    folder = lab.find(number)
    assert (folder / "LAB.md").read_text(encoding="utf-8").startswith(f"# Lab {number}:")
    assert (lab.HELD_OUT / f"check_{number}.py").is_file()
    assert (lab.HELD_OUT / "solutions" / number).is_dir()


@pytest.mark.parametrize("number", NUMBERS)
def test_check_fails_before_the_work_is_done(tmp_path, number):
    results = lab.run_checks(number, started(tmp_path, number))
    assert not lab.passed(results)


@pytest.mark.parametrize("number", NUMBERS)
def test_check_passes_on_the_reference_solution(tmp_path, number):
    work = started(tmp_path, number)
    solve(number, work)
    failed = [f"{r.name}: {r.hint}" for r in lab.run_checks(number, work) if not r.ok and r.required]
    assert not failed, "\n".join(failed)


def test_practice_project_is_clean_on_main():
    """Lab files are added by `lab.py start`, never committed into the practice project."""
    assert not (lab.WORK / "LAB.md").exists()
    assert not list(lab.WORK.glob("lab-*"))


def test_starting_a_lab_twice_keeps_the_learners_work(tmp_path):
    work = started(tmp_path, "06")
    (work / "lab-06-verdicts.toml").write_text("mine\n", encoding="utf-8")
    (work / "review" / "A.diff").write_text("# my notes\n", encoding="utf-8")
    assert lab.start("06", here=True, work=work) == 0
    assert (work / "lab-06-verdicts.toml").read_text(encoding="utf-8") == "mine\n"
    assert (work / "review" / "A.diff").read_text(encoding="utf-8") == "# my notes\n"


def test_files_only_adds_no_brief(tmp_path):
    work = started(tmp_path, "05")
    assert lab.start("06", work=work, files_only=True) == 0
    assert (work / "review" / "A.diff").is_file()
    assert lab.started_lab(work) == "05"


def test_a_broken_answer_file_is_a_message_not_a_traceback(tmp_path, capsys, monkeypatch):
    work = started(tmp_path, "06")
    (work / "lab-06-verdicts.toml").write_text('A = "reject"\n', encoding="utf-8")
    monkeypatch.setattr(lab, "PROGRESS", tmp_path / "progress.json")
    assert lab.check("06", work) == 1
    assert "Traceback" not in capsys.readouterr().out


def test_held_out_originals_match_the_practice_project():
    """The checks compare against these copies; they must not drift from practice/waybill on main."""
    import json

    sys.path.insert(0, str(lab.HELD_OUT))
    from helpers import file_hash

    originals = lab.HELD_OUT / "originals"
    manifest = json.loads((originals / "manifest.json").read_text(encoding="utf-8"))
    now = {p.relative_to(lab.WORK).as_posix(): file_hash(p) for p in lab.WORK.glob("waybill/**/*.py")}
    assert manifest == now, "run the manifest step again (labs/held-out/originals/manifest.json)"
    for name in ("rates.py", "label.py"):
        assert file_hash(originals / name) == file_hash(lab.WORK / "waybill" / name), name
