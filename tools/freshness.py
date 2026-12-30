"""Check the course's facts against GitHub's Copilot documentation and the installed Copilot CLI.

Usage::

    uv run tools/freshness.py            # fetch the docs, print a report
    uv run tools/freshness.py --write    # also write publishing/freshness-report.md

Run it every 15 days (publishing/UPDATE-PLAYBOOK.md). It reads
``course-facts.toml`` and, for each fact, looks for its ``expect`` text in
its source:

- ``page = "get-started/plans"`` is a page of docs.github.com/en/copilot,
  fetched once as Markdown;
- ``page = "cli:permissions"`` is the output of ``copilot help permissions``
  on this machine (``cli:options`` is ``copilot --help``; ``cli:mcp`` is
  ``copilot mcp --help``). The installed CLI is the authority on itself.

It reports facts whose text is gone (the lessons to fix), whether a newer
Copilot CLI has been released than ``checked_version``, and the version
installed here. Exit code 1 means something needs a person to look at it.
"""

from __future__ import annotations

import argparse
import datetime
import re
import subprocess
import sys
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FACTS = ROOT / "course-facts.toml"
REPORT = ROOT / "publishing" / "freshness-report.md"
DOCS = "https://docs.github.com/api/article/body?pathname=/en/copilot/{page}"
SHOWN = "https://docs.github.com/en/copilot/{page}"
CLI_TOPICS = {
    "options": ["--help"],
    "mcp": ["mcp", "--help"],
    "skill": ["skill", "--help"],
    "help-mcp": ["help", "mcp"],
}
PAUSE_SECONDS = 1.5  # the documentation site answers 429 when asked quickly


def fetch(page: str) -> str:
    """The text of one source: a documentation page, or the installed CLI's own help."""
    if page.startswith("cli:"):
        topic = page.removeprefix("cli:")
        command = ["copilot", *CLI_TOPICS.get(topic, ["help", topic])]
        done = subprocess.run(command, capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
        if done.returncode != 0:
            raise OSError(f"{' '.join(command)} exited {done.returncode}")
        return done.stdout
    request = urllib.request.Request(DOCS.format(page=urllib.parse.quote(page)), headers={"User-Agent": "curl/8"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                time.sleep(PAUSE_SECONDS)
                return response.read().decode("utf-8")
        except urllib.error.HTTPError as error:
            if error.code != 429 or attempt == 2:
                raise
            time.sleep(30)
    raise OSError("unreachable")


def squeeze(text: str) -> str:
    """Help output and Markdown wrap lines differently from one version to the next: compare words, not layout."""
    return re.sub(r"\s+", " ", text)


def version_key(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def is_newer(latest: str, checked: str) -> bool:
    return bool(re.fullmatch(r"\d+(\.\d+)+", latest)) and version_key(latest) > version_key(checked)


def stale_facts(facts: list[dict], pages: dict[str, str]) -> list[dict]:
    return [fact for fact in facts if squeeze(fact["expect"]) not in squeeze(pages.get(fact["page"], ""))]


def run_version(command: list[str]) -> str:
    try:
        out = subprocess.run(command, capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL).stdout
    except (OSError, subprocess.TimeoutExpired):
        return "unknown"
    match = re.search(r"\d+\.\d+\.\d+", out)
    return match.group(0) if match else "unknown"


def report(data: dict, stale: list[dict], latest: str, installed: str, failed: list[str]) -> str:
    today = datetime.date.today().isoformat()
    newer = is_newer(latest, data["checked_version"])
    lines = [
        f"# Freshness report, {today}",
        "",
        f"- Course last checked against Copilot CLI **{data['checked_version']}** on {data['checked_on']}",
        f"- Installed here: **{installed}**",
        f"- Latest release: **{latest}**" + (" (newer than the course)" if newer else ""),
        f"- Facts checked: {len(data['fact'])}, changed: **{len(stale)}**",
        "",
    ]
    if failed:
        lines += ["## Sources that could not be read", "", *[f"- {page}" for page in failed], ""]
    if stale:
        lines += ["## Facts to re-check", ""]
        for fact in stale:
            lessons = ", ".join(fact["lessons"])
            page = fact["page"]
            where = f"`copilot` ({page})" if page.startswith("cli:") else SHOWN.format(page=page)
            lines += [
                f"### {fact['id']} (lessons {lessons})",
                "",
                f"The course says: {fact['claim']}",
                "",
                f"`{fact['expect']}` is no longer in {where}",
                "",
            ]
    else:
        lines += ["Every fact still matches its source.", ""]
    if newer:
        lines += [
            "## Next",
            "",
            "Update the CLI (`copilot update`), run this again, read `/changelog` for the releases in between,",
            "rewrite Lesson 20 (What changed), then set `checked_version` and `checked_on` in course-facts.toml.",
            "",
        ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--write", action="store_true", help="write publishing/freshness-report.md")
    args = parser.parse_args(argv)
    data = tomllib.loads(FACTS.read_text(encoding="utf-8"))
    pages, failed = {}, []
    for page in sorted({fact["page"] for fact in data["fact"]}):
        try:
            pages[page] = fetch(page)
        except (OSError, subprocess.TimeoutExpired) as error:
            failed.append(f"{page}: {error}")
    stale = [fact for fact in stale_facts(data["fact"], pages) if fact["page"] in pages]
    latest = run_version(["npm", "view", "@github/copilot", "version"])
    text = report(data, stale, latest, run_version(["copilot", "--version"]), failed)
    print(text)
    if args.write:
        REPORT.write_text(text, encoding="utf-8")
    return 1 if stale or failed or is_newer(latest, data["checked_version"]) else 0


if __name__ == "__main__":
    sys.exit(main())
