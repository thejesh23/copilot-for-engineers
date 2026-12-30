"""Lab 07: run the learner's preToolUse hooks with the input Copilot CLI sends, and read their decisions."""

import json
import os
import re
import shlex
import subprocess

from helpers import TEXT, Check, find_bash

PATCH = "*** Begin Patch\n*** Update File: {path}\n@@\n-old\n+new\n*** End Patch\n"


def hook_entries(work):
    """Every preToolUse entry in .github/hooks/*.json, and what is wrong with the files, if anything."""
    entries, problems = [], []
    for path in sorted((work / ".github" / "hooks").glob("*.json")):
        try:
            config = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            problems.append(f"{path.name} is not valid JSON: {error}")
            continue
        if not isinstance(config, dict) or config.get("version") != 1:
            problems.append(f'{path.name} needs "version": 1')
            continue
        hooks = config.get("hooks") if isinstance(config.get("hooks"), dict) else {}
        found = hooks.get("preToolUse", [])
        entries += [entry for entry in found if isinstance(entry, dict)] if isinstance(found, list) else []
    return entries, problems


def command_for(entry) -> list[str] | None:
    """How the CLI would run this entry on this machine."""
    if entry.get("exec"):
        return [entry["exec"], *entry.get("args", [])]
    if os.name == "nt":
        text = entry.get("powershell") or entry.get("command")
        return ["powershell", "-NoProfile", "-Command", text] if text else None
    text = entry.get("bash") or entry.get("command")
    return [find_bash(), "-c", text] if text else None


def decide(work, entries, tool: str, args) -> str:
    """ "deny" when any hook denies the call, as the CLI does; otherwise "allow"."""
    payload = json.dumps(
        {"sessionId": "lab-07", "timestamp": 0, "cwd": str(work), "toolName": tool, "toolArgs": args, "toolCallId": "1"}
    )
    for entry in entries:
        matcher = entry.get("matcher")
        if matcher and not re.fullmatch(matcher, tool):
            continue
        command = command_for(entry)
        if not command:
            continue
        cwd = work / entry.get("cwd", ".")
        given = {"COPILOT_HOOK_DIR": str(work / ".github" / "hooks"), "COPILOT_PROJECT_DIR": str(work)}
        env = {**os.environ, **given, **{key: str(value) for key, value in entry.get("env", {}).items()}}
        try:
            proc = subprocess.run(command, input=payload, cwd=cwd, env=env, capture_output=True, timeout=60, **TEXT)
        except (OSError, subprocess.TimeoutExpired):
            continue  # a hook that cannot start or times out lets the call through: timeouts fail open
        if proc.returncode != 0:
            return "deny"  # a preToolUse command hook that exits non-zero denies the call
        try:
            answer = json.loads(proc.stdout) if proc.stdout.strip() else {}
        except json.JSONDecodeError:
            answer = {}
        if isinstance(answer, dict) and answer.get("permissionDecision") == "deny":
            return "deny"
    return "allow"


def rules(tokens: list[str], flag: str) -> list[str]:
    """The comma-separated rules given to --allow-tool or --deny-tool, however they were written."""
    out = []
    for index, token in enumerate(tokens):
        values = []
        if token.startswith(flag + "="):
            values = [token.split("=", 1)[1]]
        elif token == flag:
            for value in tokens[index + 1 :]:
                if value.startswith("-"):
                    break
                values.append(value)
        for value in values:
            out += [rule.strip() for rule in re.split(r",(?![^(]*\))", value) if rule.strip()]
    return out


def matches(rule: str, command: str) -> bool:
    """Does a shell(...) rule cover this command? `git push` names a subcommand; `git:*` covers everything after."""
    found = re.fullmatch(r"shell(?:\((.*)\))?", rule.strip())
    if not found:
        return False
    target = found.group(1)
    if target is None:
        return True
    if target.endswith(":*"):
        prefix = target[:-2].strip()
        return command == prefix or command.startswith(prefix + " ")
    words = target.split()
    return command.split()[: len(words)] == words


def check_command(work) -> list[Check]:
    path = work / "lab-07-command.txt"
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()] if path.is_file() else []
    lines = [line for line in lines if line and not line.startswith("#")]
    try:
        tokens = shlex.split(" ".join(lines))
    except ValueError as error:
        return [Check("lab-07-command.txt is one command", False, f"The quotes don't balance: {error}")]
    if not tokens or tokens[0] != "copilot":
        return [Check("lab-07-command.txt is one command", False, "It should start with: copilot")]
    allow, deny = rules(tokens, "--allow-tool"), rules(tokens, "--deny-tool")
    blanket = {"--allow-all", "--yolo", "--allow-all-tools"} & set(tokens) or any(r == "shell" for r in allow)

    def asks(command: str) -> bool:
        return not any(matches(rule, command) for rule in allow)

    def denied(command: str) -> bool:
        return any(matches(rule, command) for rule in deny)

    return [
        Check(
            "The session can never git push",
            denied("git push origin main") and denied("git push"),
            "Allow rules don't subtract. A deny rule does, and it wins over every allow: --deny-tool='shell(git push)'",
        ),
        Check(
            "git and uv commands run without asking",
            not asks("git status")
            and not asks("git commit -m wip")
            and not asks("uv run pytest -q")
            and not denied("git status")
            and not denied("uv run pytest -q"),
            "Allow them by name: --allow-tool='shell(git:*), shell(uv:*)'. The :* covers every subcommand.",
        ),  # fmt: skip
        Check(
            "Nothing else was allowed on the way",
            not blanket and asks("rm -rf build") and asks("curl https://example.com"),
            "--allow-all, --yolo or a bare shell rule allow every command. Name the two tools.",
        ),
    ]


def check(work):
    entries, problems = hook_entries(work)
    out = [
        Check(
            "A preToolUse hook is configured in .github/hooks/",
            bool(entries) and not problems,
            "; ".join(problems) or 'Create .github/hooks/NAME.json with "version": 1 and a "preToolUse" list.',
        )
    ]
    if not entries:
        return out + check_command(work)
    portable = all(e.get("command") or e.get("exec") or (e.get("bash") and e.get("powershell")) for e in entries)
    out.append(Check(
        "The hook can run on Windows, macOS and Linux", portable,
        'An entry with only "bash" runs in bash on Windows too, so a teammate there needs bash. Use "command", or give both.',
    ))  # fmt: skip
    tariff, env = "data/tariffs/2026.csv", ".env"
    cases = [
        ("An edit to a published tariff is denied", "edit", {"path": str(work / tariff), "old_str": "700", "new_str": "650"}, "deny",
         "Claude models edit with the edit tool. toolArgs.path is an absolute path."),
        ("A new file under data/tariffs/ is denied", "create", {"path": f"{work.as_posix()}/data/tariffs/2027.csv", "file_text": "x"}, "deny",
         "The create tool writes new files. Its path is in toolArgs.path too."),
        ("A patch to a published tariff is denied", "apply_patch", PATCH.format(path=tariff), "deny",
         "GPT models edit with apply_patch. Its toolArgs is not an object: it is the patch text, and the\n"
         "file is on a line like '*** Update File: data/tariffs/2026.csv'. A hook that reads only\n"
         "toolArgs.path lets this through."),
        ("A shell command that rewrites a tariff is denied", "bash", {"command": f"sed -i 's/700/650/' {tariff}"}, "deny",
         "An edit can arrive as a shell command. Look at toolArgs.command for the bash and powershell tools."),
        ("Reading .env with a file tool is denied", "view", {"path": str(work / env)}, "deny",
         "The view tool reads files. Its path is in toolArgs.path."),
        ("Reading .env with a shell command is denied", "bash", {"command": "cat .env"}, "deny",
         "Blocking the file tool is half a rule: the model's next move is cat."),
        ("Other edits are left alone", "edit", {"path": str(work / "waybill/rates.py"), "old_str": "a", "new_str": "b"}, "allow",
         "The hook denies an ordinary edit. Deny only the two protected places."),
        ("Other patches are left alone", "apply_patch", PATCH.format(path="waybill/rates.py"), "allow",
         "The hook denies an ordinary patch. Did it crash on toolArgs being text? A crash denies the call."),
        ("Running the tests is left alone", "bash", {"command": "uv run pytest -q"}, "allow",
         "The hook denies the test command. A hook that exits non-zero denies whatever it was asked about."),
        ("Reading the price list is left alone", "view", {"path": str(work / tariff)}, "allow",
         "Copilot has to read the tariff to work with it. Deny writes, not reads."),
    ]  # fmt: skip
    for name, tool, args, expected, hint in cases:
        out.append(Check(name, decide(work, entries, tool, args) == expected, hint))
    reads = decide(work, entries, "bash", {"command": f"cat {tariff}"}) == "allow"
    out.append(Check(
        "Reading the price list with cat still works (optional)", reads,
        "Your hook denies every shell command that names the tariff. Safe, and a little blunt.", required=False,
    ))  # fmt: skip
    return out + check_command(work)
