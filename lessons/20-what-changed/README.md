# Lesson 20: What changed: checked against Copilot CLI 1.0.117

**Time:** 2 minute video · 5 minutes to check your version
**Lab:** none. This lesson is replaced every 15 days.

**Checked on 2026-11-30** against Copilot CLI **1.0.117** and the GitHub
Copilot documentation of that day. **Next check: 2026-12-15.**

Copilot changes weekly. This lesson is how the course stays honest about
that: every claim that a release could make false is listed in
[`course-facts.toml`](../../course-facts.toml) with its source, a script
checks all of them, and this page says what moved.

## This edition

It is the first. 42 facts were checked: 19 against the CLI's own help, 23
against the documentation. All matched.

Three things the recordings taught the course while it was being made, each
now reflected in a lab:

- `--max-ai-credits` accepts 30 at the least (Lab 12 first asked for less).
- A model picked by auto selection failed on Copilot's side for some prompts
  on the recording day ("model … is not accessible"); those runs were
  repeated with a named model. If you meet it: run the prompt again, or pick
  a model with `/model` on a paid plan.
- Copilot reads what is in reach, including files a lab did not mean as
  context (Labs 16 and 18 were rearranged because of it).

## If you learned Copilot a while ago

| Then | Now |
|---|---|
| "Premium requests", with a multiplier per model | **AI credits**, since 1 June 2026: tokens in and out, priced by model. `/usage` shows a session's cost |
| The "coding agent" | The **cloud agent**. Same idea: assign an issue, get a draft pull request |
| Copilot in the terminal suggested a command | **Copilot CLI** (`copilot`) is a full agent: it reads, edits, runs, and has plan mode, hooks, skills and custom agents |
| Copilot CLI needed a paid plan | It is in **every plan**, Copilot Free included |
| Instructions lived in one file | `.github/copilot-instructions.md`, path-specific `*.instructions.md`, and `AGENTS.md` are all read, and combined |
| "Be careful" in the instructions | Hooks (`.github/hooks/`) enforce; instructions only ask |

## Check your own version

```bash
copilot --version
```

```bash
copilot update
```

Inside a session, `/changelog` lists what each version changed, and
`/changelog summarize` gives you the short form. When a lesson and your
screen disagree, your screen is right.

For maintainers, the whole check is one command:

```bash
uv run tools/freshness.py
```

## Found something out of date?

Open an issue on the course repository with the lesson number and what your
screen shows. The next 15-day check will pick it up.
