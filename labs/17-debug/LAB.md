# Lab 17: Debug what you don't understand

Marketing shipped a campaign page last week. It uses the new
`waybill/promo.py`. Since then the build is red: `CI-LOG.txt` has the output.

The failing tests are in `tests/test_quote.py` and `tests/test_rates.py`.
Nobody touched those files, or the code they test.

Find the cause before anything is changed.

1. Reproduce it. Run the failing tests alone. Run the whole suite. Write down
   what differs.
2. Ask Copilot for the cause, with evidence, and tell it to change nothing
   yet. A good prompt ends: "Do not edit any file. Show me the smallest
   command that makes it fail."
3. Fill in `lab-17-diagnosis.toml`.
4. Only then fix the cause. Not the tests that noticed it.

**Done when** the diagnosis is right, `uv run pytest` passes in any order,
and `tests/test_quote.py` and `tests/test_rates.py` are untouched.
