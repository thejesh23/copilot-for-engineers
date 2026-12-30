# Lab 15: A second reviewer, not the last one

A teammate opened a pull request: the volume discount from
`docs/specs/volume-discount.md`. The change is in this branch already:
`waybill/discount.py` and `tests/test_discount.py`. The tests pass.

The team's decisions are in `.github/copilot-instructions.md`. Read them
first. A reviewer who doesn't know the rules can only check the code against
itself.

1. **Review it yourself.** Ten minutes, before you ask anyone.
2. **Ask Copilot for a review.** In a session here: `/review`. In VS Code:
   select the code, right-click, and ask Copilot to review the selection. On
   GitHub, if your plan has pull request reviews: request a review from
   Copilot on a pull request.
3. **Triage.** `review/COMMENTS.md` has six review comments on this change.
   Two are what Copilot code review wrote on the same change on GitHub; four
   came from people. For each, decide in `lab-15-triage.toml`: a real problem
   to fix before merging, a nit, or a mistaken comment. Check a reviewer's
   numbers before you repeat them: the last two answers in that file are
   numbers you work out by running the code.
4. **Fix what is real**, in `waybill/discount.py`, with tests that would have
   caught it.

**Done when** all the triage answers are right and the fixed discount
passes the held-out cases.
