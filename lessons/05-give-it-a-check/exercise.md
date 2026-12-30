# Exercise 05: Lab 05, reproduce it first

```bash
uv run tools/lab.py start 05
```

```bash
cd practice/waybill
```

1. Read `ISSUE.md` yourself. Reproduce the bug by hand:

   ```bash
   uv run python -m waybill quote --weight 2000 --to 110001
   ```

2. Ask Copilot for a regression test in `tests/test_rates_regression.py`
   that fails because of this bug, and nothing else yet. Run it. **See it
   fail.**
3. Ask for the fix. Ask for the command it ran and the output.
4. Read the diff. Is the fix in the code, or did the price list change?

   ```bash
   git diff --stat
   ```

5. Run the check. You are in `practice/waybill`, so the lab tool is two folders up:

   ```bash
   uv run ../../tools/lab.py check 05
   ```

**If the check says your test does not fail on the old code,** it was
probably written after the fix, or it tests a weight that was never wrong.
The reporter said "exactly 2 kg".

**Try this too.** Start again on a clean branch
(`uv run ../../tools/lab.py start 05 --again`) with the lazy prompt "fix the bug in
ISSUE.md". Does a test appear? Does it fail on the old code? `git stash`
puts the old code back for a moment; `git stash pop` returns your change.
