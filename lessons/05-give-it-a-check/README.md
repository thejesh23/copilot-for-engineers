# Lesson 05: Give Copilot a check to run

**Time:** 2 minute video · 30 minute lab
**Lab:** `uv run tools/lab.py start 05`

The second reason a session goes wrong: Copilot had no check to run.

The loop ends with "verify". If there is nothing to verify against, that step
becomes "it looks right to me", and the model is easily pleased with its own
work. Give it something that can say no.

## What counts as a check

| Check | Good for |
|---|---|
| A test that fails today | A bug: the test is the bug report, made runnable |
| The existing test suite | A refactor: nothing may change |
| A command and its expected output | Anything with a command line |
| A linter, a type checker, a build | Whole classes of mistake at once |

The check has to be something Copilot can run and read. "Make sure it works"
is not one.

## For a bug: the failing test first

"Fix the bug in ISSUE.md" gets you a change and a sentence. This gets you
evidence:

```text
Read ISSUE.md. First write a regression test in tests/test_rates_regression.py
that fails because of this bug. Run it and show me the failure. Only then fix
the bug, and show me the whole suite passing.
```

The order matters. A test written after the fix checks what the new code
does. It may pass on the old code too, and then it proves nothing: it would
not have caught the bug, and will not catch its return.

[`recordings/lab05-check-first.txt`](../../recordings/lab05-check-first.txt)
is that prompt on Lab 05: the test is added, it fails, the fix goes in, the
suite passes, and the report says what failed before.

## The check checks the test

Lab 05's held-out check does what a careful reviewer does: it puts the old
code back under your new test. If the test still passes, the lab says "not
yet". It also runs every band edge, and confirms that the signed-off price
list was not edited to make the numbers agree.

## Ask for evidence, not adjectives

End a task with "show me the command and its output". Then read the output.
"All tests pass" in a summary is a claim. `43 passed in 0.04s` under the
command that produced it is evidence.

## In VS Code

The same prompt works in agent mode. Copilot runs the test in the integrated
terminal; you see the red, then the green, in the terminal panel and the
Testing view.

## Your turn

```bash
uv run tools/lab.py start 05
```

Then do the [exercise](exercise.md).
