"""Check the course's facts against the Claude Code documentation.

Usage::

    uv run tools/freshness.py            # fetch the docs, print a report
    uv run tools/freshness.py --write    # also write publishing/freshness-report.md

Run it every 15 days (publishing/UPDATE-PLAYBOOK.md). It reads
``course-facts.toml``, fetches each documentation page once, and reports:

- facts whose ``expect`` text is no longer on the page (the lessons to fix);
- Claude Code releases newer than ``checked_version``, from the changelog;
- the version installed on this machine.

Exit code 1 means something needs a person to look at it.
"""

from __future__ import annotations

import argparse
import datetime
import re
import subprocess
import sys
import tomllib
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FACTS = ROOT / "course-facts.toml"
REPORT = ROOT / "publishing" / "freshness-report.md"
DOCS = "https://code.claude.com/docs/en/{page}.md"
VERSION_RE = re.compile(r"^\*\*(\d+\.\d+\.\d+)\*\*\s*$", re.M)


def fetch(page: str) -> str:
    request = urllib.request.Request(DOCS.format(page=page), headers={"User-Agent": "course-freshness-check"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def version_key(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def newer_versions(changelog: str, checked: str) -> list[str]:
    found = dict.fromkeys(VERSION_RE.findall(changelog))
    return [v for v in found if version_key(v) > version_key(checked)]


def stale_facts(facts: list[dict], pages: dict[str, str]) -> list[dict]:
    return [fact for fact in facts if fact["expect"] not in pages.get(fact["page"], "")]


def installed_version() -> str:
    try:
        out = subprocess.run(["claude", "--version"], capture_output=True, text=True, timeout=30).stdout
    except (OSError, subprocess.TimeoutExpired):
        return "not installed"
    match = re.search(r"\d+\.\d+\.\d+", out)
    return match.group(0) if match else "unknown"


def report(data: dict, stale: list[dict], newer: list[str], installed: str, failed: list[str]) -> str:
    today = datetime.date.today().isoformat()
    lines = [
        f"# Freshness report, {today}",
        "",
        f"- Course last checked against Claude Code **{data['checked_version']}** on {data['checked_on']}",
        f"- Installed here: **{installed}**",
        f"- Releases since the last check: **{len(newer)}**" + (f" ({newer[-1]} to {newer[0]})" if newer else ""),
        f"- Facts checked: {len(data['fact'])}, changed: **{len(stale)}**",
        "",
    ]
    if failed:
        lines += ["## Pages that could not be fetched", "", *[f"- {page}" for page in failed], ""]
    if stale:
        lines += ["## Facts to re-check", ""]
        for fact in stale:
            lessons = ", ".join(fact["lessons"])
            lines += [
                f"### {fact['id']} (lessons {lessons})",
                "",
                f"The course says: {fact['claim']}",
                "",
                f"`{fact['expect']}` is no longer on {DOCS.format(page=fact['page'])}",
                "",
            ]
    else:
        lines += ["Every fact still matches the documentation.", ""]
    if newer:
        lines += [
            "## Next",
            "",
            "Read the changelog entries for the releases above, rewrite Lesson 20 (What changed),",
            "then set `checked_version` and `checked_on` in course-facts.toml.",
            "",
        ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--write", action="store_true", help="write publishing/freshness-report.md")
    args = parser.parse_args(argv)
    data = tomllib.loads(FACTS.read_text(encoding="utf-8"))
    pages, failed = {}, []
    for page in sorted({fact["page"] for fact in data["fact"]} | {"changelog"}):
        try:
            pages[page] = fetch(page)
        except OSError as error:
            failed.append(f"{page}: {error}")
    stale = [fact for fact in stale_facts(data["fact"], pages) if fact["page"] in pages]
    newer = newer_versions(pages.get("changelog", ""), data["checked_version"])
    text = report(data, stale, newer, installed_version(), failed)
    print(text)
    if args.write:
        REPORT.write_text(text, encoding="utf-8")
    return 1 if stale or newer or failed else 0


if __name__ == "__main__":
    sys.exit(main())
