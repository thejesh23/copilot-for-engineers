"""The Lab 06 diffs are generated from the practice project and must stay in step with it."""

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_committed_diffs_match_the_generator():
    spec = importlib.util.spec_from_file_location("make_review_diffs", ROOT / "labs/held-out/make_review_diffs.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for name, text in module.files().items():
        assert (module.OUT / name).read_text(encoding="utf-8") == text, f"{name} is stale; run make_review_diffs.py"


def test_every_diff_applies_and_leaves_the_tests_green(tmp_path):
    """Each agent said "all tests pass". That is true of every change, good or bad: the lab depends on it."""
    import shutil
    import subprocess
    import sys

    work = ROOT / "practice" / "waybill"
    for diff in sorted((ROOT / "labs/06-review-gym/start/review").glob("*.diff")):
        copy = tmp_path / diff.stem
        shutil.copytree(work, copy, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", "LAB.md", "lab-*"))
        subprocess.run(["git", "init", "-q"], cwd=copy, check=True)
        applied = subprocess.run(["git", "apply", str(diff)], cwd=copy, capture_output=True, text=True)
        assert applied.returncode == 0, f"{diff.name}: {applied.stderr}"
        tests = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=copy, capture_output=True, text=True
        )
        assert tests.returncode == 0, f"{diff.name}: {tests.stdout[-400:]}"
