"""Lab 18: start the learner's MCP server as configured and call its tool; read the workflow like a reviewer."""

import json
import re
import subprocess

import yaml
from helpers import TEXT, Check, load_answers, norm

OUTSIDER_EVENTS = {"pull_request", "pull_request_target", "issues", "issue_comment", "discussion", "discussion_comment", "fork"}  # fmt: skip
BLANKET = ("--allow-all", "--yolo", "--allow-all-tools")


def server_entry(work) -> dict | None:
    for name in (".mcp.json", ".github/mcp.json"):
        path = work / name
        if not path.is_file():
            continue
        try:
            config = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return None
        servers = config.get("mcpServers", config) if isinstance(config, dict) else {}
        entry = servers.get("carrier") if isinstance(servers, dict) else None
        if isinstance(entry, dict):
            return entry
    return None


def ask_server(work, entry: dict) -> str:
    """Speak MCP to the configured command: initialize, list the tools, call fuel_surcharge. Returns its text."""
    command = [str(entry.get("command", "")), *[str(arg) for arg in entry.get("args", [])]]
    messages = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "lab-check", "version": "1"}}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "fuel_surcharge", "arguments": {}}},
    ]  # fmt: skip
    try:
        proc = subprocess.run(
            command,
            input="\n".join(json.dumps(m) for m in messages) + "\n",
            cwd=work,
            capture_output=True,
            timeout=120,
            **TEXT,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        return f"could not start: {error}"
    for line in proc.stdout.splitlines():
        try:
            reply = json.loads(line)
        except json.JSONDecodeError:
            continue
        if reply.get("id") == 3:
            return " ".join(part.get("text", "") for part in reply.get("result", {}).get("content", []))
    return "no answer: " + (proc.stderr.strip().splitlines() or ["the command printed nothing"])[-1]


def check_workflow(work) -> list[Check]:
    path = work / ".github" / "workflows" / "weekly-report.yml"
    if not path.is_file():
        return [Check("The workflow exists", False, "Create .github/workflows/weekly-report.yml")]
    try:
        flow = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        return [Check("The workflow is valid YAML", False, str(error).splitlines()[0])]
    if not isinstance(flow, dict):
        return [Check("The workflow is valid YAML", False, "It should be a mapping with on, permissions and jobs.")]
    triggers = flow.get("on", flow.get(True))  # YAML reads a bare `on` as true
    events = {triggers} if isinstance(triggers, str) else set(triggers or [])
    jobs = flow.get("jobs") if isinstance(flow.get("jobs"), dict) else {}
    grants = [flow.get("permissions")] + [job.get("permissions") for job in jobs.values() if isinstance(job, dict)]
    grants = [grant for grant in grants if grant is not None]
    read_only = bool(grants) and all(
        isinstance(grant, dict) and all(level in ("read", "none") for level in grant.values()) for grant in grants
    )
    steps = [
        step
        for job in jobs.values()
        if isinstance(job, dict)
        for step in job.get("steps", [])
        if isinstance(step, dict)
    ]
    runs = [str(step.get("run", "")) for step in steps]
    copilot = next((run for run in runs if re.search(r"\bcopilot\b.*(\s-p\b|--prompt)", run, re.S)), "")
    env = {}
    for scope in [flow, *[job for job in jobs.values() if isinstance(job, dict)], *steps]:
        env.update(scope.get("env") or {})
    token = str(env.get("COPILOT_GITHUB_TOKEN") or env.get("GH_TOKEN") or env.get("GITHUB_TOKEN") or "")
    return [
        Check("The workflow exists", True),
        Check(
            "It starts on a schedule or by hand, not on outside events",
            bool(events) and events <= {"schedule", "workflow_dispatch"},
            "Events such as pull_request_target, issues and issue_comment let anyone on the internet put text\n"
            "in front of your agent. Start it with schedule and workflow_dispatch."
            + (f" Found: {', '.join(sorted(map(str, events & OUTSIDER_EVENTS)))}" if events & OUTSIDER_EVENTS else ""),
        ),
        Check(
            "Its token can only read", read_only,
            "Add a permissions block, with contents: read and nothing set to write. Without one, the token may\n"
            "get the repository's default, which can be read and write.",
        ),
        Check(
            "It installs and runs Copilot CLI with a prompt",
            any("@github/copilot" in run or "copilot-install" in run or "copilot-cli" in run for run in runs) and bool(copilot),
            "One step installs the CLI (npm install -g @github/copilot). Another runs copilot -p \"...\".",
        ),
        Check(
            "The Copilot token comes from a secret",
            bool(re.search(r"\$\{\{\s*(secrets\.\w+|github\.token)\s*\}\}", token)),
            "Set COPILOT_GITHUB_TOKEN in env from ${{ secrets.NAME }}. Never paste a token into a workflow file.",
        ),
        Check(
            "The run cannot ask questions and has no blanket approval",
            "--no-ask-user" in copilot and "--allow-tool" in copilot and not any(flag in copilot for flag in BLANKET),
            "--no-ask-user, and --allow-tool with exactly what the report needs. Not --allow-all.",
        ),
    ]  # fmt: skip


def check(work):
    entry = server_entry(work)
    if entry is None:
        out = [Check("A server named carrier is configured in .mcp.json", False, 'Add {"mcpServers": {"carrier": {"type": "local", "command": ..., "args": [...]}}} to .mcp.json')]  # fmt: skip
    else:
        answer = ask_server(work, entry)
        out = [
            Check("A server named carrier is configured in .mcp.json", True),
            Check(
                "The configured command starts the server, and its tool answers",
                "1375" in answer,
                f"The check ran your command in this directory and called fuel_surcharge. It got: {answer[:200]}",
            ),
        ]
    answers, loaded = load_answers(work, "lab-18-answers.toml")
    if answers is None:
        out.append(loaded)
    else:
        rate = norm(answers.get("fuel_rate_percent", "")).rstrip("%").strip()
        out += [
            Check("fuel_rate_percent", rate in ("13.75", "13.750"), "Ask Copilot for this week's rate, with the server connected. 12.5 is the constant in the code, not this week's rate."),
            Check("tool_name", norm(answers.get("tool_name", "")).split("-")[-1].split("/")[-1].split(".")[-1] == "fuel_surcharge", "The approval prompt, and /mcp, show the tool's name."),
        ]  # fmt: skip
    return out + check_workflow(work)
