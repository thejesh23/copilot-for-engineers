# Lesson 08: Change a default, on purpose: permissions, models and AI credits

**Time:** 3 minute video · 15 minute lab
**Lab:** `uv run tools/lab.py start 08`

The fourth reason a session goes wrong: a default cost more than the task was
worth. More prompts than you could read, a bigger model than the job needed,
a session that carried last week's conversation into today's request.

Defaults are sensible. This lesson is about changing one deliberately, and
knowing what you gave up.

## How much to be asked

| Mode | What happens | You give up |
|---|---|---|
| **Manual** (the start) | Copilot asks before a command that is not read-only, a file edit, a URL. You can answer "Yes, and don't ask again for this command in this repo" | Time |
| **Assisted** (`/permissions assisted`) | A model judges each request; safe ones run, the rest come to you. About 0.1 AI credit a judgement | A little oversight. The judge can be wrong, and is not a security boundary |
| **Allow all** (`/allow-all`, `--allow-all`, `--yolo`) | No questions | Your oversight of each action |

Deny rules and hooks hold in every mode. So do an organization's rules, and
a command that asks to run outside the sandbox always prompts. Before
allow-all, limit what a command can reach: `/sandbox enable` runs Copilot's shell commands inside an
operating-system sandbox.

**The smallest change is usually the right one.** Tired of approving
`uv run pytest`? Approve that command for this repository. Not everything.

## How far to let it go

`Shift+Tab` cycles the modes of a session:

- **Interactive.** It works, then waits for you.
- **Plan.** It researches, asks questions and writes a plan. No edits until
  you accept. For anything with more than a few files (Lesson 16).
- **Autopilot.** It keeps going through successive steps without waiting.
  A request that would need your approval is denied, so it needs allow rules.

Two controls stop a run that goes round in circles:
`--max-autopilot-continues` (5 by default) and `--max-ai-credits`, a soft
limit for the session; 30 is the smallest value the CLI accepts
([`recordings/lab08-credit-limit.txt`](../../recordings/lab08-credit-limit.txt)).
`/limits` shows and changes it.

In a `-p` run nobody can answer a prompt: a request that no rule allows is
denied (Lesson 12).

## Which model

On Copilot Free the model is chosen for you (auto). On paid plans `/model`
picks one, and `/model auto` hands the choice back.

- **Lighter models:** renames, formatting, docs, a well-scoped change.
- **Reasoning models:** a design decision, a bug nobody understands.

Use as much capability as the task needs, and as little as necessary. A
bigger model on a small task costs more and can do worse: it overthinks, and
changes things you did not ask about.

## What it costs

Copilot is billed in AI credits: tokens in and out, priced by model. The
allowance resets on the first of each month. The end of every run shows the
bill. This one is in
[`recordings/lab08-the-bill.txt`](../../recordings/lab08-the-bill.txt):

```text
Changes    +0 -0
AI Credits 0.16 (10s)
Tokens     ↑ 78.2k (72.6k cached, 5.6k written) • ↓ 265 (60 reasoning)
```

That was one question about a file of 23 lines, on a light model named with
`--model`. Seventy-eight thousand tokens went in: most of what you pay for
is context. The same file holds the same question with the model left to the
automatic choice, on a paid plan: **7.64 credits**, nearly fifty times as
much.

The 24 Copilot CLI runs recorded for this course's labs cost 8.39 credits in
total, between 0.06 and 0.95 each, all on light models. Each file's header
has its number. Your runs will differ: the model decides most of it, and on
Copilot Free the model is chosen for you. Inside a session, `/usage` shows
the total and `/context` shows what fills the context window.

Three habits keep it low:

1. **A new session for a new task.** `/new` or `/clear`. A long thread sends
   its whole history with every request.
2. **Say when to stop.** "Run the tests and stop there."
3. **Match the model to the job.** A lighter one for a rename, a reasoning
   one for the bug nobody understands.

## In VS Code

The agents dropdown has Ask, Plan and Agent, and the model picker is in the
chat input. Tool approvals are per command; read the choices your version
offers before you pick the widest one.

## Your turn

```bash
uv run tools/lab.py start 08
```

Ten situations, in the [exercise](exercise.md).
