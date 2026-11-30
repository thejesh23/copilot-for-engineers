# Exercise 15: Lab 15, triage a review

```bash
uv run tools/lab.py start 15
```

```bash
cd practice/waybill
```

A teammate's change is in this branch: `waybill/discount.py` and
`tests/test_discount.py`. The team's decisions are in
`.github/copilot-instructions.md`.

1. **Review it yourself first.** Ten minutes. Write down what you find
   before you read anyone else's comments.
2. **Ask Copilot.** In a session here:

   ```text
   /review the changes in waybill/discount.py and tests/test_discount.py against docs/specs/volume-discount.md
   ```

   In VS Code: select the function, right-click, Review.
3. **Triage** the six comments in `review/COMMENTS.md` into
   `lab-15-triage.toml`. For comment B, work out the two numbers yourself.
4. **Fix what is real**, with tests that would have caught each problem.
5. From the repository root:

   ```bash
   uv run tools/lab.py check 15
   ```

**Try this too.** Move `.github/copilot-instructions.md` out of the folder
(`git mv` it somewhere, or rename it), start a new session, and run the same
`/review`. Which finding disappears? Put the file back.

**On a paid plan:** push the teammate's change as a pull request in your own
copy of Waybill (Lesson 14's exercise) and run
`gh pr edit NUMBER --add-reviewer @copilot`. Compare its comments with A and
B.
