# Exercise 06: Lab 06, the review gym

```bash
uv run tools/lab.py start 06
```

```bash
cd practice/waybill
```

Six changes are in `review/`: `A.task.md` has the request and what the agent
said when it finished, `A.diff` has the change.

1. Read all six yourself, in the order from the lesson: tests, file list,
   error handling, code. Write a first verdict for each in
   `lab-06-verdicts.toml`.
2. Try one. Apply it, run the tests, undo it:

   ```bash
   git apply review/C.diff
   ```

   ```bash
   uv run pytest -q
   ```

   ```bash
   git apply -R review/C.diff
   ```

   Green. What did that tell you? (Change C is the lesson's worked
   example, so you have seen its answer. The other five are yours.)
3. Now ask Copilot for a second opinion on the ones you were least sure of,
   in a new session, with the prompt from `LAB.md`.
4. Run the check. You are in `practice/waybill`, so the lab tool is two folders up:

   ```bash
   uv run ../../tools/lab.py check 06
   ```

**Notice** where the second opinion and you disagreed, and who was right.

**Try this too.** Ask the reviewer about a change you judged fine. A
reviewer that always finds something is as little use as one that never
does.
