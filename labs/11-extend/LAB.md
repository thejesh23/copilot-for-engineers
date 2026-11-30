# Lab 11: A skill and a custom agent, when each earns its place

Two things keep coming up in Waybill.

**Every release, someone writes the release notes by hand**, in the same
format, from the same commands. That is a procedure Copilot should load when
it is needed and not carry around otherwise: a skill.

Create `.github/skills/release-notes/SKILL.md`:

- front matter with `name: release-notes` and a `description` that says what
  it does and when to use it (Copilot reads only the description until the
  skill is needed);
- the steps: which command lists the changes since the last tag, how to
  group them, what never goes in;
- under 40 lines.

**Every change deserves a reviewer that did not write it**, and that cannot
"helpfully" fix what it finds. That is a specialist with fewer tools: a
custom agent.

Create `.github/agents/reviewer.agent.md`:

- front matter with a `description`, and `tools` limited to reading and
  searching: no editing, no shell;
- instructions: report problems that affect correctness, name the file and
  line, do not fix anything;
- under 40 lines.

Then use it on Lab 06's changes: `uv run tools/lab.py start 06 --files-only`
from the repository root, and here:

```text
copilot --agent reviewer -p "Review review/C.diff against review/C.task.md"
```

**Done when** the check passes.
