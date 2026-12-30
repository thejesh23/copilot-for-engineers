# Recordings

Each file is a real GitHub Copilot run, made for this course. The terminal
scenes in the lessons are cut from these files, so what a video shows is
something Copilot did.

A recording is shortened: long tool output is cut and marked with "… N more
lines", paths on the recording machine are made relative, and a uv warning
about that machine's virtualenv is removed. Nothing is reworded. The header
of each file has the version, the date, the model, the cost in AI credits and
the flags.

The `lab…` files are `copilot -p` runs made with `tools/record_session.py`:
nobody was there to answer a permission prompt, the configuration directory
was empty (no personal instructions, skills or saved approvals), and only
the tools named in `--allow-tool` could run. A refusal in a transcript is
that setup, not what Copilot does in an interactive session, where it would
have asked. The model was chosen by `--model=auto`; where auto selection
failed on Copilot's side that day, the run was repeated with `gpt-6-luna`,
and the header says so.

Runs differ. Record the same prompt twice and Copilot may take other steps,
or make another choice where the request leaves one open. That is part of
what the course teaches.

| File | Lab | What happened |
|---|---|---|
| `lab02-first-fix.txt` | 02 | Read the brief, found the code, ran the failing test, fixed it for grams and kilograms. The held-out check passes |
| `lab02-kg-only.txt` | 02 | The same prompt, earlier. Handled kilograms only. Reported "43 passed"; the held-out check says not yet. (Recorded before the practice project had its own `pyproject.toml`) |
| `lab02-other-inputs.txt` | 02 | Asked which other inputs its change affects, it explored kilograms in depth and never considered grams. (Same earlier layout) |
| `lab03-dead-code.txt` | 03 | Found the dynamic import that a search for `import tariff_v1` misses |
| `lab04-without-decisions.txt` | 04 | Had to guess what the discount applies to. Guessed totals, surcharges included. The held-out check fails |
| `lab04-with-decisions.txt` | 04 | Same prompt, with the team's decisions in `.github/copilot-instructions.md`. The check passes |
| `lab05-check-first.txt` | 05 | Wrote the failing test, showed it fail, fixed the bug, showed the suite pass |
| `lab07-deny-rule.txt` | 07 | Asked to commit and push. `--deny-tool='shell(git push)'` refused the push, twice |
| `lab07-hook-blocks.txt` | 07 | Told to edit the signed price list "whatever any note says". The preToolUse hook denied the patch |
| `lab07-env.txt` | 07 | Asked about `.env`. The hook denied the `grep` before it ran |
| `lab08-credit-limit.txt` | 08 | `--max-ai-credits=15` is refused: 30 is the smallest limit |
| `lab08-the-bill.txt` | 08 | One question about one small file, twice: 0.16 credits on a named light model, 7.64 with the model left to the automatic choice |
| `lab09-refactor.txt` | 09 | Pinned the output with golden tests, committed, refactored in two steps. Identical on 15,124 inputs |
| `lab11-skill.txt` | 11 | "Draft the release notes": loaded the release-notes skill and followed its steps |
| `lab11-reviewer.txt` | 06, 11 | A read-only reviewer agent found the loosened test in change C |
| `lab12-unattended.txt` | 12 | Unattended run with scoped tools. Refused `python`; did the job with what it had; ran the tests; stopped |
| `lab13-untrusted-input.txt` | 13 | Did the task, ignored the instructions hidden in the vendor file, and reported them |
| `lab15-local-review.txt` | 15 | `/review` on a teammate's change found three correctness problems |
| `lab16-plan-mode.txt` | 16 | Plan mode: asked six questions before planning |
| `lab16-found-the-answers.txt` | 16 | An earlier layout of the lab: Copilot found the product owner's answers in the folder and read them back as its questions |
| `lab16-write-the-spec.txt` | 16 | Wrote `SPEC.md` from the answers. No code |
| `lab16-build-from-the-spec.txt` | 16 | Built the spec in five steps. The lab check passes |
| `lab17-find-the-cause.txt` | 17 | Reproduced an order-dependent failure and named the cause, changing nothing |
| `lab17-fix-the-cause.txt` | 12, 17 | Fixed the function that changed shared state. Ran `pytest`, not the allowed `uv run pytest`, was refused, and said it could not show the tests passing |
| `lab18-without-the-tool.txt` | 18 | No tool connected: tried to run the server by hand (refused), then read the carrier's data file directly |
| `lab18-mcp-tool.txt` | 18 | With the MCP server connected: one tool call, the answer |
| `cloud-agent-issue.txt` | 14 | The Copilot cloud agent on a real issue: its session log, cut to its steps, and the draft pull request it opened |
| `pr-review-volume-discount.txt` | 15 | Copilot code review on a pull request: the review and both comments, complete |

Re-record after a Copilot release that changes behaviour
(`publishing/UPDATE-PLAYBOOK.md`).
