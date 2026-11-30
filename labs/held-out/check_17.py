import os
import subprocess
import sys

from helpers import HERE, HIDDEN, TEXT, Check, child_env, file_hash, load_answers, norm, run_pytest

UNTOUCHED = {
    "tests/test_quote.py": "e160a67fc13e67f483a52181abd31a1b0742aac48053af3a4effce4e8e68d198",
    "tests/test_rates.py": "cd827942d166caca15c3e9d2f627dee115c0c59badba8d381a29bac0f67913cf",
}


def suite_passes_in_reverse(work) -> bool:
    """The same tests, files in the opposite order. A bug that depends on order shows up in one of the two."""
    files = sorted((str(p) for p in (work / "tests").glob("test_*.py")), reverse=True)
    command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-c", str(HERE / "pytest.ini")]
    proc = subprocess.run(
        [*command, "--rootdir", str(work), *files],
        cwd=work,
        env=child_env(work),
        capture_output=True,
        timeout=120,
        **TEXT,
    )
    return proc.returncode == 0


def check(work):
    out = []
    answers, loaded = load_answers(work, "lab-17-diagnosis.toml")
    if answers is None:
        out.append(loaded)
    else:
        out += [
            Check("fails_alone", norm(answers.get("fails_alone", "")) in ("no", "false"), "Run it: uv run pytest -q tests/test_quote.py"),
            Check(
                "runs_first", norm(answers.get("runs_first", "")).replace(os.sep, "/").removeprefix("./") in ("tests/test_promo.py", "test_promo.py"),
                "Run pairs: uv run pytest -q tests/test_X.py tests/test_quote.py. Which X turns it red? What is new this week?",
            ),
            Check("cause_function", norm(answers.get("cause_function", "")).rstrip("()").split(".")[-1] == "promo_bands", "Which function changes something that outlives the call?"),
            Check("kind", norm(answers.get("kind", "")) == "shared-state", "Nothing here depends on time. The assertions were right last week."),
        ]  # fmt: skip
    for name, digest in UNTOUCHED.items():
        same = (work / name).is_file() and file_hash(work / name) == digest
        out.append(Check(
            f"{name} is untouched", same,
            "The tests that noticed the bug are not the bug. Restore the file: git restore " + name,
        ))  # fmt: skip
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's tests pass", ok, tail))
    out.append(Check(
        "They pass in the opposite order too", suite_passes_in_reverse(work),
        "The suite is green one way round and red the other. The cause is still there; something is hiding it.",
    ))  # fmt: skip
    ok, tail = run_pytest(HIDDEN / "test_17.py", work)
    out.append(Check(
        "Held-out cases pass (campaign prices right; real prices untouched; no compounding)", ok,
        "A fixture that clears the cache between tests makes the suite green and leaves the page wrong:\n"
        "inside one process, a campaign still changes the real prices. Fix the function that changes them.\n" + tail,
    ))  # fmt: skip
    return out
