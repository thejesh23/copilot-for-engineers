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
   a paid plan, on GitHub: request a review from Copilot on a pull request.
3. **Triage.** `review/COMMENTS.md` has seven review comments on this change.
   Some came from Copilot's review of the same change on GitHub, and some
   from people. For each, decide in `lab-15-triage.toml`: a real problem to
   fix before merging, a nit, or a mistaken comment.
4. **Fix what is real**, in `waybill/discount.py`, with tests that would have
   caught it.

**Done when** all seven triage answers are right and the fixed discount
passes the held-out cases.
