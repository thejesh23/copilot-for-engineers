# Lab 05: Give Copilot a check to run

`ISSUE.md` is a bug report from a depot. Fix it the way a careful engineer
would: reproduce it first.

1. Have Copilot write a regression test in `tests/test_rates_regression.py`
   that fails because of this bug. Run it. See it fail.
2. Then have Copilot fix the bug and run the tests until they pass.
3. Ask for evidence: the command it ran, and the output.

**Done when** your regression test fails on the old code, passes on the new
code, and `uv run pytest` passes.
