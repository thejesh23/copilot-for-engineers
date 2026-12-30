"""Start and check the course labs.

Usage::

    uv run tools/lab.py list
    uv run tools/lab.py start 05      # new branch, the lab's files copied into practice/waybill and committed
    uv run tools/lab.py check 05      # run the held-out checks and print pass or fail
    uv run tools/lab.py status

A lab has the number of its lesson. ``start`` puts the brief at
``practice/waybill/LAB.md``, so everything Copilot needs is inside the
directory you run it in. The checks live in ``labs/held-out/``, outside that
directory, the way CI or a reviewer sits outside your editor.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LABS = ROOT / "labs"
HELD_OUT = LABS / "held-out"
WORK = ROOT / "practice" / "waybill"
PROGRESS = ROOT / ".labs-progress.json"


def lab_dirs() -> dict[str, Path]:
    return {p.name[:2]: p for p in sorted(LABS.iterdir()) if p.is_dir() and p.name[:2].isdigit()}


def find(number: str) -> Path:
    labs = lab_dirs()
    key = number.zfill(2)
    if key not in labs:
        sys.exit(f"No lab {number}. Labs: {', '.join(labs)}")
    return labs[key]


def overlay(source: Path, target: Path, keep: str = "") -> list[str]:
    """Copy every file under ``source`` to the same place under ``target``. Returns what it copied.

    ``keep="answers"`` leaves an existing ``lab-*`` answer file alone. ``keep="all"`` leaves every
    existing file alone, so starting a lab a second time never undoes the learner's work.
    """
    copied = []
    for path in sorted(p for p in source.rglob("*") if p.is_file()):
        relative = path.relative_to(source)
        exists = (target / relative).exists()
        if exists and (keep == "all" or (keep == "answers" and path.name.startswith("lab-"))):
            continue
        (target / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target / relative)
        copied.append(relative.as_posix())
    return copied


def shown(path: Path) -> str:
    return path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path)


def git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")


def run_setup(lab: Path, work: Path) -> None:
    """Some labs need more than files: ``setup.py`` in the lab folder builds it (a git history, say)."""
    script = lab / "setup.py"
    if script.is_file():
        spec = importlib.util.spec_from_file_location(f"setup_{lab.name[:2]}", script)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.setup(work)


def started_lab(work: Path) -> str:
    """The number of the lab whose brief is in ``work``, or "" when there is none."""
    brief = work / "LAB.md"
    first = brief.read_text(encoding="utf-8").splitlines()[:1] if brief.is_file() else []
    return first[0][6:8] if first and first[0].startswith("# Lab ") else ""


def switch_to(branch: str) -> bool:
    """Go to the lab's branch. A new one starts from main, so one lab's work never leaks into the next."""
    if git("switch", branch).returncode == 0:
        return True
    base = "main" if git("rev-parse", "--verify", "--quiet", "main").returncode == 0 else "HEAD"
    return git("switch", "-c", branch, base).returncode == 0


def fresh_branch(number: str) -> str:
    """lab-NN-2, lab-NN-3, ...: the first name not taken yet."""
    taken = git("branch", "--list", f"lab-{number}*", "--format=%(refname:short)").stdout.split()
    return next(name for name in (f"lab-{number}-{n}" for n in range(2, 100)) if name not in taken)


def commit_start(number: str, work: Path) -> None:
    """Commit the lab's starting files, so `git diff` shows only what was done in the lab and
    `git restore` can bring a starting file back. Files git ignores (a lab's .env) stay uncommitted."""
    git("add", "--", shown(work))
    if git("diff", "--cached", "--quiet").returncode == 0:
        return
    done = git("commit", "-q", "-m", f"Start Lab {number}", "--", shown(work))
    if done.returncode == 0:
        print(f'  committed as "Start Lab {number}": git diff now shows only your work.')
    else:
        git("reset", "-q", "--", shown(work))
        print("  (not committed: set git's user.name and user.email if you want the starting files in a commit)")


def start(number: str, here: bool = False, work: Path = WORK, files_only: bool = False, again: bool = False) -> int:
    lab = find(number)
    number = lab.name[:2]
    branch = fresh_branch(number) if again else f"lab-{number}"
    if files_only:
        for name in overlay(lab / "start", work, keep="all") if (lab / "start").is_dir() else []:
            print(f"  added {shown(work)}/{name}")
        return 0
    in_git = git("rev-parse", "--is-inside-work-tree").returncode == 0
    if not here and in_git and git("branch", "--show-current").stdout.strip() != branch:
        if git("status", "--porcelain").stdout.strip():
            print("You have uncommitted changes, probably from the last lab. Keep them on that lab's branch:")
            print("  git add -A")
            print('  git commit -m "Lab work"')
            print("then run this again. Or pass --here to start the lab on the branch you are on.")
            return 1
        if not switch_to(branch):
            print(f"Could not switch to branch {branch}.")
            return 1
        print(f"On branch {branch}.")
    again = started_lab(work) == number and not again
    copied = overlay(lab / "start", work, keep="all" if again else "answers") if (lab / "start").is_dir() else []
    shutil.copyfile(lab / "LAB.md", work / "LAB.md")
    run_setup(lab, work)
    for name in copied:
        print(f"  added {shown(work)}/{name}")
    if in_git and work.is_relative_to(ROOT):
        commit_start(number, work)
    if again:
        print("  This lab was already started here. Your files were kept; only missing ones were added.")
    print(f"\nThe brief is {shown(work)}/LAB.md. Work in {shown(work)}/, then run the check.")
    if work.is_relative_to(ROOT):
        up = "/".join([".."] * len(work.relative_to(ROOT).parts))
        print(f"  from {shown(work)}:      uv run {up}/tools/lab.py check {number}")
    print(f"  from the repository root:  uv run tools/lab.py check {number}")
    return 0


def load_check(number: str):
    path = HELD_OUT / f"check_{number}.py"
    spec = importlib.util.spec_from_file_location(f"check_{number}", path)
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(HELD_OUT))
    spec.loader.exec_module(module)
    return module


def run_checks(number: str, work: Path = WORK) -> list:
    return load_check(number.zfill(2)).check(work)


def passed(results: list) -> bool:
    """A lab passes when every required check does. Optional ones are shown, for the learner to see."""
    return all(r.ok for r in results if getattr(r, "required", True))


def check(number: str, work: Path = WORK) -> int:
    lab = find(number)
    try:
        results = run_checks(lab.name[:2], work)
    except Exception as error:  # a check must never show a learner a traceback
        print(f"✘ The check could not read your files ({type(error).__name__}: {error}).")
        print("    Look at the file it names: a key may have the wrong type, or the file may be missing.")
        print(f"\nLab {lab.name[:2]}: not yet")
        return 1
    for result in results:
        print(f"{'✔' if result.ok else '✘'} {result.name}")
        if not result.ok and result.hint:
            for line in result.hint.splitlines():
                print(f"    {line}")
    done = passed(results)
    print(f"\nLab {lab.name[:2]}: {'PASS' if done else 'not yet'} ({sum(r.ok for r in results)}/{len(results)})")
    progress = json.loads(PROGRESS.read_text(encoding="utf-8")) if PROGRESS.is_file() else {}
    progress[lab.name[:2]] = done
    PROGRESS.write_text(json.dumps(progress, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 0 if done else 1


def status() -> int:
    progress = json.loads(PROGRESS.read_text(encoding="utf-8")) if PROGRESS.is_file() else {}
    for number, lab in lab_dirs().items():
        mark = {True: "✔ passed", False: "✘ not yet"}.get(progress.get(number), "· not started")
        print(f"{number}  {lab.name[3:]:28} {mark}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    sub.add_parser("status")
    p_start = sub.add_parser("start")
    p_start.add_argument("number")
    p_start.add_argument("--here", action="store_true", help="stay on the current branch")
    p_start.add_argument("--again", action="store_true", help="a clean copy of the lab on a new branch (lab-NN-2)")
    p_start.add_argument("--files-only", action="store_true", help="only add the lab's files: no brief, no branch")
    p_check = sub.add_parser("check")
    p_check.add_argument("number")
    args = parser.parse_args(argv)
    if sys.version_info < (3, 12):  # noqa: UP036 (someone may run this with an older system Python)
        sys.exit("The labs need Python 3.12 or newer. Run them with uv: uv run tools/lab.py " + " ".join(sys.argv[1:]))
    if args.command in ("list", "status"):
        return status()
    if args.command == "start":
        return start(args.number, args.here, files_only=args.files_only, again=args.again)
    return check(args.number)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
