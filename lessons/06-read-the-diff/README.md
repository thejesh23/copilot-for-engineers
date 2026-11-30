# Lesson 06: Read the diff like a reviewer

**Time:** 2 minute video · 30 minute lab
**Lab:** `uv run tools/lab.py start 06`

Copilot finishes with a summary: what it did, and "all tests pass". The
summary is written by the author of the change. The diff is what will run.

## Five ways a change is wrong while its tests pass

| | What it looks like in the diff |
|---|---|
| **Tests weakened** | An assertion loosened (`== 150` became `>= 100`), deleted, or skipped, in the same change as the code it tests |
| **Hard-coded** | The reported example appears in the code: `if text == "1.5kg"` |
| **Scope creep** | Files the request never mentioned. A rename "while I was there" |
| **Swallowed error** | A new `except` that returns a default; a result that used to be reported and now is not |
| **Wrong behaviour** | Does something near the request: another message, another exit code, stdout where stderr was asked |

Every one of these leaves the test suite green. Lab 06 has six changes; each
agent said its tests pass, and each is telling the truth.

## A reading order

1. **The tests first.** Any change to an existing test is a claim that the
   old expectation was wrong. Was it?
2. **The request against the file list.** Count the files. Does each one
   belong to what was asked?
3. **Every line that handles an error.** What happens to the failure now?
   Who finds out?
4. **Then the code.**

`git diff` shows it. In a Copilot CLI session, `/diff` shows the changes
made in the current directory. In a lab, the starting files were committed
when the lab started, so the diff is only the session's work.

## A second opinion that didn't write it

A model reviewing its own change in the same session tends to agree with
itself. A fresh reviewer has no stake:

```text
Review review/C.diff against the request in review/C.task.md.
Report only problems that affect correctness, and skip style.
```

[`recordings/lab11-reviewer.txt`](../../recordings/lab11-reviewer.txt) is a
read-only reviewer agent (you build it in Lesson 11) on change C. It names
the file and the line. In a session, `/review` runs Copilot's own review
agent on your changes. Lesson 15 goes further.

A second opinion is one more reader, not a verdict. You still read the diff.

## In VS Code

Agent mode shows each edit inline in the editor, with controls to keep or
undo it, file by file. The Source Control view shows the whole change. Read
it there before you commit.

## Your turn

```bash
uv run tools/lab.py start 06
```

Then do the [exercise](exercise.md).
