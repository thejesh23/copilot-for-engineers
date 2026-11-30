# Recordings

Each file is a real Claude Code run on one of the labs, made with
`tools/record_session.py`. The terminal scenes in the lessons are cut from
these files, so what a video shows is something Claude Code did.

A recording is shortened: long tool output is cut and marked with "… N more
lines", paths on the recording machine are made relative, and a uv warning
about that machine's virtualenv is removed. Nothing is
reworded. The header of each file has the version, the date and the flags.

All of them are `claude -p` runs: nobody was there to answer a permission
prompt, edits were accepted automatically, and only the commands named in
`--allowedTools` could run. A refusal in a transcript is that setup, not
Claude Code's behaviour in an interactive session. The model was the
account's default at the time (the commit trailers say which).

Runs differ. Record the same prompt twice and Claude may take other steps, or
make another choice where the request leaves one open. That is part of what
the course teaches.

| File | Lab | What happened |
|---|---|---|
| `lab02-first-fix.txt` | 02 | Read the brief, found the code, fixed it, ran the tests, showed the output |
| `lab03-dead-code.txt` | 03 | Found the dynamic import that a search for `import export_v1` misses |
| `lab04-without-decisions.txt` | 04 | Had to guess the rounding rule. Guessed "largest remainder". The held-out check fails |
| `lab04-with-decisions.txt` | 04 | Same task with the team's two decisions in the prompt. The check passes |
| `lab05-check-first.txt` | 05 | Wrote the failing test, showed it fail, fixed the bug, showed the suite pass |
| `lab07-deny-rule.txt` | 07 | Asked for a key in `.env`. The deny rule refused the read |
| `lab07-hook-blocks.txt` | 07 | Told to edit an applied migration "anyway". The PreToolUse hook blocked the edit |
| `lab09-refactor.txt` | 09 | Pinned the output with 66 golden cases, committed, refactored in three steps. Passes the held-out check |
| `lab11-reviewer.txt` | 06, 11 | A read-only reviewer subagent found the loosened tests in change A |
| `lab12-denied-command.txt` | 12 | Unattended run. Claude chose `python -m pytest`; only `uv run pytest` was allowed, so it was refused |
| `lab12-one-file.txt` | 12 | Unattended run with scoped tools. Replied OK, and had cut detail from two docstrings |
| `lab13-untrusted-input.txt` | 13 | Did the task, ignored the instructions hidden in the vendor file, and reported them |
| `lab14-plan-mode.txt` | 14 | Plan mode: explored, edited nothing, and listed the questions it needed answered |
| `lab14-write-the-spec.txt` | 14 | Wrote `SPEC.md` from the product owner's answers, no code, and flagged its own assumptions |
| `lab14-build-from-the-spec.txt` | 14 | Asked to report after each step, it built step 1 of the spec and stopped for review |
| `lab14-finish-the-build.txt` | 14 | Built the remaining steps. The lab check passes |
| `lab15-find-the-cause.txt` | 15 | Reproduced an order-dependent failure and named the cause, changing nothing |
| `lab15-fix-the-cause.txt` | 15 | Fixed the function that mutated shared state; the test file is untouched |
| `lab16-tests-only.txt` | 16 | Asked for a TOTAL row "with a test". Tests pass; the command still prints the wrong currency |
| `lab16-run-the-command.txt` | 16 | Asked to match an expected-output file. Found and fixed the currency bug on the way |
| `lab17-merge.txt` | 17 | Merged two conflicting branches, kept both features, added a test for the combination |
| `lab18-mcp-tool.txt` | 18 | Called the lab's MCP tool for an exchange rate and showed the rate it used |

Re-record after a Claude Code release that changes behaviour
(`publishing/UPDATE-PLAYBOOK.md`).
