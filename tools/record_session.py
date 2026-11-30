"""Record a real GitHub Copilot CLI run and keep a short, readable transcript of it.

Usage::

    uv run tools/record_session.py NAME --cwd DIR "the prompt" [-- extra copilot flags]

Runs ``copilot -p`` with ``--output-format json`` in DIR and writes
``recordings/NAME.txt``: the prompt, each tool call with the first lines of
its result, and what Copilot said. The lessons' terminal scenes are cut from
these files, so what a video shows is something Copilot really did.

Nothing here is replayed or invented. A transcript is shortened (long output
is cut, and marked), never reworded.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "recordings"
RESULT_LINES = 6
WIDTH = 160
PATH_TOOLS = {"view", "edit", "create", "str_replace_editor", "show_file"}


def describe(name: str, arguments: dict) -> str:
    """One line for a tool call: the tool and the argument a reader cares about."""
    if name in ("bash", "powershell"):
        return f"{name}({arguments.get('command', '')})"
    if name in PATH_TOOLS:
        return f"{name}({arguments.get('path', '')})"
    if name in ("grep", "glob", "rg"):
        where = arguments.get("path") or arguments.get("glob") or ""
        return f"{name}({arguments.get('pattern', '')}{', ' + where if where else ''})"
    if name == "task":
        return f"task({arguments.get('agent_type', '')}: {arguments.get('description', '')})"
    if name == "report_intent":
        return ""
    shown = ", ".join(f"{key}={str(value)[:60]}" for key, value in list(arguments.items())[:2])
    return f"{name}({shown})"


def scrub(text: str, cwd: Path) -> str:
    """Drop this machine's paths and user name: the working directory becomes relative, home becomes ``~``."""
    here = cwd.resolve()
    for path in (str(here), str(here).removeprefix("/private")):  # macOS prints /tmp with and without /private
        text = text.replace(f"cd {path} && ", "").replace(f"{path}/", "").replace(path, ".")
    for root in (str(here.parent.parent), str(here.parent.parent).removeprefix("/private")):
        text = text.replace(root, "<repo>")
    text = text.replace(str(Path.home()), "~")
    text = re.sub(r"/(?:private/)?tmp/claude-[^\s;\"')]+", "<tmp>", text)
    text = re.sub(rf"\b{re.escape(Path.home().name)}\b", "you", text)
    text = re.sub(r"\n?<shellId: \d+ completed with exit code 0>", "", text)
    text = re.sub(r"<shellId: \d+ completed with exit code (\d+)>", r"(exit code \1)", text)
    return re.sub(r"warning: `VIRTUAL_ENV=[^\n]*\n?", "", text)  # uv noise about the recording machine


def clip(text: str, lines: int = RESULT_LINES) -> list[str]:
    """The first lines of a tool result and its last line, which is usually the one that says what happened."""
    rows = [row.rstrip()[:WIDTH] for row in text.strip().splitlines() if row.strip()]
    if len(rows) > lines:
        rows = [*rows[: lines - 2], f"… {len(rows) - lines + 1} more lines", rows[-1]]
    return rows


def result_text(data: dict) -> str:
    """What a tool gave back, or why it did not run."""
    result = data.get("result") or {}
    error = data.get("error") or {}
    if isinstance(error, dict):
        error = error.get("message", "")
    text = result.get("content") if isinstance(result, dict) else str(result)
    if not data.get("success", True):
        return f"✗ {error or text or 'failed'}"
    return text or ""


def condense(events: list[dict], cwd: Path) -> list[str]:
    out: list[str] = []
    for event in events:
        data = event.get("data", {})
        if event.get("type") == "assistant.message":
            text = scrub(data.get("content") or "", cwd).strip()
            if text:
                out += ["", *[f"● {row}" if i == 0 else f"  {row}" for i, row in enumerate(text.splitlines())]]
            for request in data.get("toolRequests") or []:
                line = scrub(describe(request.get("name", ""), request.get("arguments") or {}), cwd)
                if line:
                    out += ["", f"● {line}"]
        elif event.get("type") == "tool.execution_complete":
            rows = clip(scrub(result_text(data), cwd))
            out += [f"  └ {row}" if i == 0 else f"    {row}" for i, row in enumerate(rows)]
    return out


def models_used(events: list[dict]) -> str:
    seen: list[str] = []
    for event in events:
        model = event.get("data", {}).get("model") if event.get("type") == "assistant.message" else None
        if model and model not in seen:
            seen.append(model)
    return ", ".join(seen) or "?"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("name")
    parser.add_argument("prompt")
    parser.add_argument("--cwd", type=Path, required=True)
    parser.add_argument("extra", nargs="*", help="flags passed on to copilot, after --")
    args = parser.parse_args(argv)

    version = subprocess.run(["copilot", "--version"], capture_output=True, text=True).stdout.splitlines()[0]
    version = version.strip().rstrip(".")
    command = ["copilot", "-p", args.prompt, "--output-format", "json", "--no-auto-update", *args.extra]
    proc = subprocess.run(command, cwd=args.cwd, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    events = [json.loads(line) for line in proc.stdout.splitlines() if line.startswith("{")]
    final = next((e for e in reversed(events) if e.get("type") == "result"), {})
    usage = final.get("usage", {})
    shown = " ".join(a if a.startswith("-") and "=" not in a else _quote_flag(a) for a in args.extra)
    header = [
        f"# Recorded with {version} on {datetime.date.today().isoformat()}",
        f'# Command: copilot -p "…" {shown}'.rstrip(),
        f"# Model: {models_used(events)}   AI credits: {usage.get('premiumRequests', '?')}"
        f"   Seconds: {round(usage.get('sessionDurationMs', 0) / 1000)}",
        "# Long tool output is cut and marked. Nothing is reworded.",
        "",
        *[f"> {row}" for row in args.prompt.splitlines()],
    ]
    OUT.mkdir(exist_ok=True)
    (OUT / "raw").mkdir(exist_ok=True)
    keep = [line for line in proc.stdout.splitlines() if '"ephemeral":true' not in line.replace(" ", "")]
    (OUT / "raw" / f"{args.name}.jsonl").write_text("\n".join(keep) + "\n", encoding="utf-8")
    (OUT / f"{args.name}.txt").write_text("\n".join([*header, *condense(events, args.cwd)]) + "\n", encoding="utf-8")
    print(f"recordings/{args.name}.txt  ({usage.get('premiumRequests', '?')} AI credits, exit {proc.returncode})")
    if proc.returncode != 0 or proc.stderr.strip():
        print(proc.stderr[-800:], file=sys.stderr)
    return proc.returncode


def _quote_flag(flag: str) -> str:
    """--allow-tool=write, shell(uv:*)  ->  --allow-tool='write, shell(uv:*)', as a person would type it."""
    if flag.startswith("-") and "=" in flag:
        key, value = flag.split("=", 1)
        return f"{key}='{value}'" if re.search(r"[\s()*,]", value) else flag
    return f'"{flag}"'


if __name__ == "__main__":
    sys.exit(main())
