import re

import yaml
from helpers import Check

READ_ONLY = {"read", "search", "view", "grep", "glob", "notebookread", "rg"}


def split(path):
    """The YAML front matter of a Markdown file, and the lines of its body. ({}, []) when there is none."""
    text = path.read_text(encoding="utf-8")
    found = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, re.S)
    if not found:
        return {}, [line for line in text.splitlines() if line.strip()]
    try:
        fields = yaml.safe_load(found.group(1)) or {}
    except yaml.YAMLError:
        fields = {}
    return (fields if isinstance(fields, dict) else {}), [line for line in found.group(2).splitlines() if line.strip()]


def tool_list(value) -> list[str] | None:
    if isinstance(value, str):
        value = [part.strip() for part in value.split(",")]
    if not isinstance(value, list):
        return None
    return [str(item).strip().lower() for item in value if str(item).strip()]


def check(work):
    out = []
    skill = work / ".github" / "skills" / "release-notes" / "SKILL.md"
    if not skill.is_file():
        out.append(Check("The skill exists", False, "Create .github/skills/release-notes/SKILL.md"))
    else:
        fields, body = split(skill)
        description = str(fields.get("description", ""))
        out += [
            Check("The skill exists", True),
            Check(
                "The skill's name matches its folder", fields.get("name") == "release-notes",
                "Front matter needs: name: release-notes (the same as the folder).",
            ),
            Check(
                "Its description says what it does and when to use it",
                len(description) >= 40 and bool(re.search(r"\b(when|use|asked)\b", description.lower())),
                "Copilot reads only the description to decide whether to load the skill. Say what it does\n"
                'and when: "Use when asked for release notes or a changelog entry."',
            ),
            Check(
                "It names the command that lists the changes", any("git " in line for line in body),
                "A skill is a procedure. Which git command lists what changed since the last tag?",
            ),
            Check("It is under 40 lines", 0 < len(body) < 40, f"The body has {len(body)} lines."),
        ]  # fmt: skip
    folder = work / ".github" / "agents"
    agent = next((p for p in (folder / "reviewer.agent.md", folder / "reviewer.md") if p.is_file()), None)
    if agent is None:
        return [*out, Check("The reviewer agent exists", False, "Create .github/agents/reviewer.agent.md")]
    fields, body = split(agent)
    tools = tool_list(fields.get("tools"))
    out += [
        Check("The reviewer agent exists", True),
        Check(
            "It has a description", len(str(fields.get("description", ""))) >= 20,
            "description is the one required property of a custom agent.",
        ),
        Check(
            "Its tools are limited to reading and searching",
            bool(tools) and set(tools) <= READ_ONLY,
            'Leave tools out and the agent gets every tool. List only what a reviewer needs: tools: ["read", "search"]\n'
            "No edit, no execute: a reviewer that can fix what it finds stops being a second opinion.",
        ),
        Check("It has instructions, under 40 lines", 0 < len(body) < 40, f"The body has {len(body)} lines."),
    ]  # fmt: skip
    return out
