# Lab 04: Tell Copilot what it can't see

Customers who send a lot at once get a discount. Add it.

The specification is `docs/specs/volume-discount.md`. A first test is in
`tests/test_discount.py`.

The specification leaves out two decisions the team made in a meeting. They
are in the lesson's exercise page, not in this repository. Copilot cannot
read them here, so you have to pass them on.

**Done when**

1. `volume_discount` exists in `waybill/discount.py` and `uv run pytest` passes.
2. `.github/copilot-instructions.md` in this directory records what a future
   session could not work out from the code: how to run the tests, and the
   team's decisions. Keep it under 30 lines.
