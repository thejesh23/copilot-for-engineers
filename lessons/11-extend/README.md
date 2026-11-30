# Lesson 11: Skills and custom agents: when each earns its place

**Time:** 3 minute video · 30 minute lab
**Lab:** `uv run tools/lab.py start 11`

Copilot can be extended in half a dozen ways. Courses usually tour them. That
gets the order wrong: you end up with a folder of customizations and no
problem any of them solves.

Add one when its trigger shows up.

| When this happens | Add | Where it lives |
|---|---|---|
| Copilot keeps not knowing a fact about the project | An **instruction** (Lesson 04) | `.github/copilot-instructions.md` |
| You explained the same procedure a second time | A **skill** | `.github/skills/NAME/SKILL.md` |
| You want a specialist with its own instructions and fewer tools | A **custom agent** | `.github/agents/NAME.agent.md` |
| A rule must hold whatever the model decides | A **hook** (Lesson 07) | `.github/hooks/NAME.json` |
| The answer is in a system outside the repository | An **MCP server** (Lesson 18) | `.mcp.json` |

## A skill: a procedure, loaded when needed

An instruction is read in every session. A skill is not. Copilot sees only
each skill's `name` and `description` until a task matches; then it loads the
rest. So a long procedure costs nothing on the days it is not used.

```markdown
---
name: release-notes
description: Draft Waybill release notes from the commits since the last tag. Use when asked for release notes or a changelog entry.
---

1. Find the last release: `git describe --tags --abbrev=0`.
2. List what changed since: `git log --oneline LAST_TAG..HEAD`.
3. Group under Fixed, Changed, Added. …
```

**The description does the work.** It is the only part Copilot reads when
deciding. Say what the skill does and when to use it.

In [`recordings/lab11-skill.txt`](../../recordings/lab11-skill.txt) the
prompt is "Draft the release notes for the next release." The first tool
call is `skill(skill=release-notes)`, and the commands that follow are the
ones the skill lists.

`copilot skill list` shows the skills a session would find. A skill is a
folder: it can hold scripts and templates beside `SKILL.md`. Skills you
install from elsewhere run with your permissions, so read them first.

## A custom agent: a specialist with fewer tools

```markdown
---
name: reviewer
description: Reviews a change against its request and reports correctness problems. Read-only.
tools: ["read", "search"]
---

You review a change you did not write. You cannot edit files or run commands. …
```

- `description` is required.
- `tools` is the point. Leave it out and the agent has every tool. With
  `["read", "search"]` it cannot edit and cannot run a shell, whatever it is
  asked.
- Use it with `copilot --agent reviewer`, or `/agent` in a session. Copilot
  can also hand work to it as a subagent, with its own context.

[`recordings/lab11-reviewer.txt`](../../recordings/lab11-reviewer.txt) is
that agent on a change from Lab 06.

A reviewer that can edit will "helpfully" fix what it finds, and then you
have two changes nobody reviewed. Fewer tools is the feature.

## What is already there

Before you build one, check what Copilot ships: `/review` and
`/security-review` (review agents), `/rubber-duck` (a critique of your
current work), `/research`, and an explore subagent it uses on its own.

## In VS Code

Skills and custom agents are read from the same folders. Custom agents appear
in the agents dropdown. VS Code also has **prompt files**
(`.github/prompts/NAME.prompt.md`): a saved prompt with inputs, run by hand
from the chat. Copilot CLI does not read prompt files.

## Your turn

```bash
uv run tools/lab.py start 11
```

Then do the [exercise](exercise.md).
