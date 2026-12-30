# Exercise 03: Lab 03, six questions

```bash
uv run tools/lab.py start 03
```

```bash
cd practice/waybill
```

The questions are in `lab-03-answers.toml`. Nothing needs changing in the
code, and the check fails if anything did.

1. Ask Copilot each question. End your prompt with: "Give the file and line,
   or the command you ran. Do not change any file."
2. Before you write an answer down, check it: open the line, or run the
   command yourself.
3. For question 5, run the quote. Don't ask for the number.
4. Run the check. You are in `practice/waybill`, so the lab tool is two folders up:

   ```bash
   uv run ../../tools/lab.py check 03
   ```

**Notice** which answers Copilot got right at once, and which needed a
second question. On Windows PowerShell, the exit code of the last command is
`$LASTEXITCODE`; in bash it is `$?`.

**Try this too.** Ask question 2 two ways: "Is the docstring of quote()
right?" and "What does each surcharge function read from its context? Give
the lines." Compare how easy each answer is to check.
