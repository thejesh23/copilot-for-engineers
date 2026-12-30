# Exercise 02: Lab 02, your first fix

```bash
uv run tools/lab.py start 02
```

```bash
cd practice/waybill
```

```bash
uv run pytest -q
```

One test fails. Start Copilot (`copilot`, or agent mode in VS Code).

1. Give Copilot the task in your own words, or use the prompt from the lesson.
2. **Watch the first minute.** Which files does it read? Which commands does
   it ask to run? Answer each prompt on its merits.
3. When it says it is done, read the diff before you believe it:

   ```bash
   git diff
   ```

   The lab's starting files were committed when the lab started, so the diff
   shows only this session's work. Did it change the given test? Did it
   change anything you didn't expect?
4. Run the check. You are in `practice/waybill`, so the lab tool is two folders up:

   ```bash
   uv run ../../tools/lab.py check 02
   ```

**If the check says the held-out cases fail,** the fix handles the one
example in the test and little else. Read the hint. Then tell Copilot what it
could not have known, and try again.

**Try this too.** Commit your work (`git add -A`, then `git commit -m "Lab 02"`),
and get a clean copy of the lab on a new branch:
`uv run ../../tools/lab.py start 02 --again`. In a new session give a lazier
prompt: `make the failing test pass`. Run the check. Compare the two diffs
with `git diff lab-02 lab-02-2 -- waybill` (still in `practice/waybill`,
where `waybill` is the package folder).
