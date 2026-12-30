# Lesson 09: Steer the session: Esc, rewind, and a refactor that changes nothing

**Time:** 3 minute video · 45 minute lab
**Lab:** `uv run tools/lab.py start 09`

A session is not a request and an answer. It is something you steer while it
moves. This lesson is the controls, and then a job that needs them: a
refactor, where the only correct amount of change in behaviour is none.

## The controls

| You want to | Do this |
|---|---|
| Redirect it while it works | Type and press Enter. A prompt sent while Copilot is working is steering: it is taken into the current task |
| Say what to do after this | `Ctrl+Q` (or `Ctrl+Enter`) queues the prompt: it runs when the current task finishes |
| Refuse one action, with a reason | At a permission prompt: "No, and tell Copilot what to do differently" |
| Stop it | `Esc` twice, or `Ctrl+C` once |
| Go back | `Esc` twice when it is idle, or `/rewind` (`/undo`): pick an earlier prompt, and restore the conversation only, or the conversation and the files |
| See what changed | `/diff` |
| Start over on a new task | `/new` or `/clear` |

**Rewind cannot be undone.** Later turns are removed from the session. It
restores only files Copilot changed, and skips a file you edited since.
`/fork` first if you want to keep the conversation.

**git is the other undo, and the one that lasts.** A commit when the tests
are green is a checkpoint that survives the session, the machine and your
memory. `git restore FILE` brings one file back; a lab's starting files are
committed for exactly this.

## A refactor is the test of all this

`waybill/label.py` prints the depot's manifest summary. It is one function of
seventy lines with a branch for every option. It works. The task is to make
it readable without changing one character of what it prints.

The order is everything:

1. **Pin the behaviour first.** Characterization tests ("golden" tests)
   record what the code prints today, for many inputs, as exact strings. Run
   them. Commit.
2. **Small steps.** One extraction, the tests, a commit.
3. **Red means back, not forward.** When a step breaks a golden test, do not
   fix the test and do not patch around it. Go back to the last green commit
   and take a smaller step.

[`recordings/lab09-refactor.txt`](../../recordings/lab09-refactor.txt): asked
to work in that order, Copilot wrote the golden tests, committed them,
refactored in two steps with a commit after each, and the result is
identical to the original on 15,124 inputs.

The held-out check compares your refactored function with the original on
every combination of options. It also changes one word in a copy of the
summary and runs your golden tests: if they still pass, they were not
comparing the output.

## In VS Code

Agent mode keeps checkpoints: each request can be restored from the chat, and
each edit can be kept or undone. The stop button interrupts a run. Commit
from the Source Control view when the tests are green.

## Your turn

```bash
uv run tools/lab.py start 09
```

Then do the [exercise](exercise.md).
