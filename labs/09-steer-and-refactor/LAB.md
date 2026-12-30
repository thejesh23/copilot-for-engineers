# Lab 09: Steer the session, and a refactor that changes nothing

`waybill/label.py` prints the manifest summary the depot tapes to every
pallet. It was written in 2019 and patched since. It works. Nobody wants to
touch it, and next month it needs a new column.

Refactor `render_summary` so the next change is safe to make. Change nothing
that it prints. Not one character, for any option.

1. Before any change, pin what it prints today: have Copilot write
   characterization tests in `tests/test_label_golden.py`. Run them. Commit.
2. Refactor in small steps. Run the tests after each. Commit when green.
3. If a step goes wrong, go back: `/rewind`, or `git restore`.

**Done when** `render_summary(rows, opts=None)` prints exactly what it did
before for every combination of options, `uv run pytest` passes, and the
file is made of short functions. The check counts: at least three functions
in `waybill/label.py`, none longer than 25 lines, none with more than six
branches. An `if`, a loop, a conditional expression and an `and`/`or` each
count as one branch.
