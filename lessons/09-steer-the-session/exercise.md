# Exercise 09: Lab 09, the refactor

```bash
uv run tools/lab.py start 09
```

```bash
cd practice/waybill
```

1. Read `waybill/label.py` yourself for two minutes. Find three things about
   it you would not have guessed (what happens with a width under 40? an
   empty manifest? a limit of 0?).
2. Ask Copilot for characterization tests in `tests/test_label_golden.py`
   that pin the exact output, for many combinations of options. Run them.
   Commit:

   ```bash
   git add -A
   ```

   ```bash
   git commit -m "Pin the summary's output"
   ```

3. Refactor in small steps. After each: the tests, then a commit.
4. **Use the controls once, on purpose.** Let Copilot make a step, then press
   `Esc` twice while it is idle and rewind that turn with its files. Check
   with `git status` that the files are back.
5. Run the check. You are in `practice/waybill`, so the lab tool is two folders up:

   ```bash
   uv run ../../tools/lab.py check 09
   ```

**If the check says some input prints differently,** your golden tests
missed it. Go back to the last good commit, add that case to the golden
tests first, see it pass on the old code, then refactor again.

**If it says your golden tests don't notice a change,** they assert too
little (a line count, a substring). Pin the whole string.
