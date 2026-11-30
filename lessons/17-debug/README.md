# Lesson 17: Debug what you don't understand

**Time:** 2 minute video · 40 minute lab
**Lab:** `uv run tools/lab.py start 17`

The build is red. The failing tests are in files nobody touched, testing code
nobody touched. Ask Copilot to "fix the failing tests" and it will, in the
shortest way available: it changes the tests, or it changes the code under
them until the numbers agree. The suite goes green and the bug stays.

A bug you don't understand has a cause somewhere else. Find it first.

## Cause before fix

**1. Reproduce it, small.** Not "the suite fails" but the shortest command
that fails, and the shortest that passes. The difference between the two is
where the cause lives.

**2. Ask for the cause, and forbid the fix.**

```text
CI is red: see CI-LOG.txt. The failing tests and the code they test have not
changed. Find the cause. Do not edit any file. Show me the smallest command
that makes it fail, and the smallest that passes.
```

"Do not edit any file" is doing real work. Without it, an agent that finds a
plausible cause fixes it on the way past, and you never get to judge the
diagnosis.

**3. Judge the diagnosis.** A diagnosis you can trust comes with two
commands you can run. Run them.

**4. Then fix the cause.** Not the tests that noticed it.

## A real one

[`recordings/lab17-find-the-cause.txt`](../../recordings/lab17-find-the-cause.txt):
Copilot ran the failing files alone (they pass), then in pairs, and came
back with:

- the smallest failing command: `tests/test_promo.py` followed by one test
  from `tests/test_rates.py`;
- the smallest passing command: that one test alone;
- the cause: `promo_bands()` changes the dictionaries that `bands()` caches
  and hands to every caller. A 20% campaign discount on zone A stays in
  memory, and every later price is wrong;
- and: "No files were changed."

That is a bug in shared state, and it shows only when tests run in a
particular order. It also means the campaign page corrupts real prices in
production, in any process that shows a campaign before it quotes. The red
build was a favour.

[`recordings/lab17-fix-the-cause.txt`](../../recordings/lab17-fix-the-cause.txt)
then fixes `promo_bands` to return new rows. One file. (That run could not
show the tests passing: Lesson 12 explains why.)

## Fixes that hide it

The held-out check rejects three tempting fixes:

- **Editing `tests/test_quote.py` or `tests/test_rates.py`.** They are
  compared with the originals.
- **A fixture that clears the cache between tests.** The suite goes green.
  Inside one process, a campaign still changes real prices: a held-out test
  calls both in a row.
- **Renaming a test file so it runs last.** The check runs the files in the
  opposite order too.

## In VS Code

The Testing view runs one test, or a selection, with a click: use it for the
"alone, then in pairs" step. Ask mode, or agent mode with "do not edit any
file", gives you the diagnosis.

## Your turn

```bash
uv run tools/lab.py start 17
```

Then do the [exercise](exercise.md).
