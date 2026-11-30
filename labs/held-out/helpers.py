"""Shared pieces for the held-out lab checks."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import tomllib
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORIGINALS = HERE / "originals"
HIDDEN = HERE / "hidden"


@dataclass
class Check:
    name: str
    ok: bool
    hint: str = ""
    required: bool = True  # False: shown to the learner, but the lab can pass without it


TEXT = {"text": True, "encoding": "utf-8", "errors": "replace"}  # the same on Windows, macOS and Linux


def child_env(work: Path, **extra: str) -> dict[str, str]:
    """The environment for a child Python: the learner's code importable, UTF-8 in and out on every platform."""
    base = {"PYTHONPATH": str(work), "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"}
    return {**os.environ, **base, **extra}


def find_bash() -> str:
    """Bash, as hooks are run with it. On Windows that is Git Bash, not the WSL launcher in System32."""
    if os.name != "nt":
        return "bash"
    candidates = []
    try:
        exec_path = subprocess.run(["git", "--exec-path"], capture_output=True, **TEXT).stdout.strip()
        if exec_path:  # .../Git/mingw64/libexec/git-core
            candidates.append(Path(exec_path).parents[2] / "bin" / "bash.exe")
    except OSError:
        pass
    for root in (os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)"), os.environ.get("LOCALAPPDATA")):
        if root:
            candidates += [
                Path(root) / "Git" / "bin" / "bash.exe",
                Path(root) / "Programs" / "Git" / "bin" / "bash.exe",
            ]
    for candidate in candidates:
        if candidate.is_file():
            return str(candidate)
    return shutil.which("bash") or "bash"


def run_pytest(tests: Path | list[Path], work: Path, select: str = "") -> tuple[bool, str]:
    """Run test files against the code in ``work``. Returns (passed, short output)."""
    paths = [tests] if isinstance(tests, Path) else tests
    env = child_env(work)
    command = [sys.executable, "-m", "pytest", "-q", "-x", "--no-header", "-p", "no:cacheprovider"]
    command += ["-c", str(HERE / "pytest.ini"), "--rootdir", str(work), *map(str, paths)]
    command += ["-k", select] if select else []
    proc = subprocess.run(command, cwd=work, env=env, capture_output=True, timeout=120, **TEXT)
    return proc.returncode == 0, failure_lines(proc.stdout + proc.stderr)


def failure_lines(output: str, limit: int = 6) -> str:
    """The lines of pytest output that say what failed, without the source listing."""
    keep = [
        line.rstrip()
        for line in output.splitlines()
        if line.startswith(("E  ", "FAILED", "ERROR")) and line[1:].strip() and "+  where" not in line
    ]
    return "\n".join(keep[:limit]) or "\n".join(output.strip().splitlines()[-3:])


def copy_of(work: Path, replace: dict[str, Path] | None = None) -> tempfile.TemporaryDirectory:
    """A throwaway copy of ``work``, with some files swapped for other versions."""
    tmp = tempfile.TemporaryDirectory()
    target = Path(tmp.name) / "work"
    shutil.copytree(work, target, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache", ".venv", ".git"))
    for relative, source in (replace or {}).items():
        shutil.copyfile(source, target / relative)
    return tmp


def load_answers(work: Path, name: str) -> tuple[dict | None, Check]:
    path = work / name
    if not path.is_file():
        return None, Check(f"{name} exists", False, f"Run the lab's start command again to get {name}.")
    try:
        return tomllib.loads(path.read_text(encoding="utf-8")), Check(f"{name} is valid TOML", True)
    except tomllib.TOMLDecodeError as error:
        return None, Check(f"{name} is valid TOML", False, str(error))


def file_hash(path: Path) -> str:
    """A hash that ignores line endings, so a Windows checkout with CRLF still matches."""
    import hashlib

    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def changed_code(work: Path) -> list[str]:
    """Files of the waybill package that differ from the course's starting version, or are new or gone."""
    import json

    manifest = json.loads((ORIGINALS / "manifest.json").read_text(encoding="utf-8"))
    now = {p.relative_to(work).as_posix(): file_hash(p) for p in work.glob("waybill/**/*.py")}
    return sorted(name for name in manifest.keys() | now.keys() if manifest.get(name) != now.get(name))


def norm(value: object) -> str:
    return str(value).strip().lower()


def front_matter(text: str) -> tuple[dict[str, str], str]:
    """The ``key: value`` block between ``---`` lines at the top of a Markdown file, and the rest."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    fields: dict[str, str] = {}
    for i, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            return fields, "\n".join(lines[i + 1 :])
        key, sep, value = line.partition(":")
        if sep and not line.startswith((" ", "\t", "-")):
            fields[key.strip()] = value.strip().strip("\"'")
    return {}, text
