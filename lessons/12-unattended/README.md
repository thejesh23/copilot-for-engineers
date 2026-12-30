# Lesson 12: Let it run without you

**Time:** 2 minute video · 30 minute lab
**Lab:** `uv run tools/lab.py start 12`

Some work does not need you watching: docstrings on forty functions, a
dependency bump across a dozen packages, a nightly report. Copilot can run
it unattended. Then every decision you would have made at the keyboard has to
be made before it starts.

## One prompt, no person

```bash
copilot -p "Add a one-line docstring to every public function in waybill/ that has none. Change nothing else. When you are done, run uv run pytest -q and show the output. Stop there." --no-ask-user --allow-tool='write, shell(uv:*)' --deny-tool='shell(git push)' --max-ai-credits=30 --share=overnight-run.md
```

| Part | What it decides |
|---|---|
| `-p "…"` | The whole task, with the check to run and where to stop. Nobody will say "now run the tests" |
| `--no-ask-user` | It may not pause to ask a question. It decides, or it stops |
| `--allow-tool='write, shell(uv:*)'` | File edits, and commands that start with `uv`. That is narrow, not harmless: `uv run` can run any program. In a `-p` run a request that no rule allows is **denied**: there is nobody to ask |
| `--deny-tool='shell(git push)'` | A `git push` command is refused, tonight and after someone widens the allow list. A deny rule matches the command, not what a script does |
| `--max-ai-credits=30` | A run going in circles stops near here. 30 is the smallest value; it is a soft cap |
| `--share=overnight-run.md` | The whole session as a file, for the morning |

Two more for stricter jobs: `--available-tools` followed by a list of tool
names makes those the only tools the model can see (the list has to include
the edit tool your model uses, `apply_patch` or `edit` and `create`: Lesson
07), and `--sandbox` runs the session's shell commands inside the
operating-system sandbox.

`--allow-all` and `--yolo` are not on this list. Unattended is exactly when
blanket approval costs the most.

## What "denied" looks like

[`recordings/lab12-unattended.txt`](../../recordings/lab12-unattended.txt) is
that command on Lab 12. Early on Copilot reaches for `python` to list the
functions. Only `uv` was allowed: **permission denied**. It finds them
another way, adds six docstrings, runs `uv run pytest -q`, and stops.

[`recordings/lab17-fix-the-cause.txt`](../../recordings/lab17-fix-the-cause.txt)
is a run that went less smoothly. Its fix was right. But it ran `pytest`
and `python -m pytest`, not `uv run pytest`, and both were denied. Its
report says so:

> I couldn't show the suite passing: both `python -m pytest -q` and
> `pytest -q` were blocked before execution.

That honesty is worth having, and it is the reason to **name the exact test
command** in the prompt or the instructions file. The scoping worked. The
prompt was missing a fact.

## The morning sign-off

An unattended run ends with a person. In this order:

1. Read the end of the transcript: what it says it did, and what it could
   not do.
2. `git diff --stat`: are these the files you expected? Then read the diff.
3. Run the check yourself: `uv run pytest -q`.

Only then commit.

## Autopilot is the interactive cousin

`--autopilot` (or `Shift+Tab` to Autopilot) lets a session continue through
successive steps without waiting for you. It is about continuing, not about
permission: without allow rules its requests are denied too.
`--max-autopilot-continues` (5 by default) and `--max-ai-credits` bound it.

## In VS Code

Unattended runs are a terminal and CI matter: use the CLI. In the editor, the
equivalent caution is the auto-approve settings for terminal commands: allow
named commands, not everything.

## Your turn

```bash
uv run tools/lab.py start 12
```

Then do the [exercise](exercise.md).
