"""Waybill's two hard rules, as a preToolUse hook. Reads the tool call on stdin, prints a decision."""

import json
import re
import sys

READ_ONLY = re.compile(r"^\s*(cat|head|tail|wc|ls|grep|rg|sort|diff|less|more|type|Get-Content)\b[^>|;&]*$")
SECRET = re.compile(r"(^|[\s/\\'\"=<])\.env($|[\s'\";|&>)])")


def deny(reason: str) -> None:
    print(json.dumps({"permissionDecision": "deny", "permissionDecisionReason": reason}))
    sys.exit(0)


def touched(args) -> list[str]:
    """The files a tool call names. GPT models edit with apply_patch, whose argument is the patch text."""
    if isinstance(args, str):
        return re.findall(r"^\*\*\* (?:Update File|Add File|Delete File|Move to): (.+)$", args, re.M)
    if isinstance(args, dict) and isinstance(args.get("path"), str):
        return [args["path"]]
    return []


event = json.load(sys.stdin)
tool, args = event.get("toolName", ""), event.get("toolArgs")
paths = [path.replace("\\", "/") for path in touched(args)]

if any(path.split("/")[-1] == ".env" for path in paths):
    deny("Rule 2: nobody reads or writes .env. Ask the person for the value you need.")
if tool not in ("view", "grep", "rg", "glob") and any("data/tariffs/" in f"/{path}" for path in paths):
    deny("Rule 1: a published tariff is never edited. A price change is a new file, signed by Finance.")
if tool in ("bash", "powershell") and isinstance(args, dict):
    command = args.get("command", "")
    if SECRET.search(command):
        deny("Rule 2: nobody reads .env, in a shell command either.")
    if "data/tariffs" in command.replace("\\", "/") and not READ_ONLY.match(command):
        deny("Rule 1: this command could change a published tariff. Read it with cat, or change the code.")
