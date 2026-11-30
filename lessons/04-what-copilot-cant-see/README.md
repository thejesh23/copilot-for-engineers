# Lesson 04: Tell Copilot what it can't see

**Time:** 3 minute video · 30 minute lab
**Lab:** `uv run tools/lab.py start 04`

The first reason a session goes wrong: Copilot could not see something.

It reads your code. It does not read your meetings, your chat threads, or the
thing everybody on the team just knows. When a task depends on one of those,
Copilot does not stop. It guesses, builds on the guess, and reports success.

## Watch it guess

Lab 04 asks for a volume discount: 5% off for ten parcels or more. The spec
does not say what the 5% is taken from, or when it is rounded. The team
decided both in a meeting.

[`recordings/lab04-without-decisions.txt`](../../recordings/lab04-without-decisions.txt):
Copilot took 5% of the quote totals, surcharges included. Its tests pass. It
even wrote an instructions file, and said honestly that it had recorded
assumptions. The held-out check fails: `assert 253 == 225`.

[`recordings/lab04-with-decisions.txt`](../../recordings/lab04-with-decisions.txt):
the same prompt, with the team's two decisions in
`.github/copilot-instructions.md`. Base prices only, rounded once. The check
passes.

Nothing about the model changed between the two runs.

## Where instructions live

| File | Applies to | Read by |
|---|---|---|
| `.github/copilot-instructions.md` | The whole repository | Copilot CLI, VS Code, the cloud agent, code review, Copilot Chat on GitHub |
| `.github/instructions/NAME.instructions.md` with `applyTo: "tests/**/*.py"` in its front matter | Files that match the pattern | Copilot CLI, VS Code, the cloud agent, code review |
| `AGENTS.md` | The directory it is in, and below | Copilot CLI, VS Code, the cloud agent, and other coding agents |
| `~/.copilot/copilot-instructions.md` | You, in every repository | Copilot CLI |

Copilot CLI finds these in the repository root, in the directory you started
it in, and in between. It combines them; there is no order of precedence, so
don't let them disagree. A change takes effect in a new session.

Two commands show what is loaded:

```bash
copilot instruction list
```

and, inside a session, `/instructions`. `/init` drafts a first file from the
repository; read the draft, and cut it.

## What earns a line

An instructions file is read at the start of every session. Every line costs
a little attention, every time. Keep what Copilot cannot work out from the
code:

- the exact command that runs the tests;
- decisions made somewhere else: "discounts apply to base prices only";
- conventions that differ from the usual: "money is integer cents".

Leave out what the code already says: the file layout, what a module does.
Don't shout. Current models follow a plain sentence, and a rule that must
have no exceptions does not belong in a file that asks (Lesson 07).

## In VS Code

VS Code reads the same `.github/copilot-instructions.md`, at the top of the
folder you opened. Chat shows which instruction files it used under the
response's references.

## Your turn

```bash
uv run tools/lab.py start 04
```

The two decisions are on the [exercise page](exercise.md), not in the lab
folder. That is the point.
