# Exercise 12: Lab 12, an unattended run

```bash
uv run tools/lab.py start 12
```

```bash
cd practice/waybill
```

1. Write the command in `lab-12-run.txt`. One command; it may span several
   lines. `LAB.md` lists what it has to do.
2. Answer the three questions in `lab-12-preflight.toml`.
3. Run the check. You are in `practice/waybill`, so the lab tool is two folders up:

   ```bash
   uv run ../../tools/lab.py check 12
   ```

4. **Run your command**, from `practice/waybill`. Then do the morning
   sign-off, in order:
   - the end of the transcript file you named;
   - `git diff --stat`, then `git diff`;
   - `uv run pytest -q`, yourself.

**Notice** whether anything was denied during the run (search the transcript
for "denied"). Was the denial the harness doing its job, or your prompt
leaving something out?

**Try this too.** Remove `--allow-tool` and run it again. Read how the run
ends when every edit is denied.
