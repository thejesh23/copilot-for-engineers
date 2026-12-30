# Exercise 14: Lab 14, the issue, the environment, the review

```bash
uv run tools/lab.py start 14
```

```bash
cd practice/waybill
```

**Part A.** Write the issue in `lab-14-issue.md`. The request: `waybill
manifest` should be able to print a currency symbol other than `$`.
`render_summary` already takes a `currency` option; the command line does
not pass it. Copilot can draft the issue; you decide what done looks like.

**Part B.** Write `.github/workflows/copilot-setup-steps.yml`. The agent's
machine needs the code, uv, and Waybill's dependencies.

**Part C.** Review the real pull request in `review/`.

1. Read `cloud-agent-issue.md`, then `cloud-agent-pr.md`.
2. Put only its test on today's code, and run it:

   ```bash
   git apply review/cloud-agent-pr-tests-only.diff
   ```

   ```bash
   uv run pytest -q tests/test_rates_regression.py
   ```

3. Now the whole change: undo the first step
   (`git apply -R review/cloud-agent-pr-tests-only.diff`), then
   `git apply review/cloud-agent-pr.diff`. Go down the issue's four
   checkboxes, running something for each.
4. Undo it again, so your lab folder holds only your own files, and answer
   `lab-14-review.toml`.

Then run the check. You are in `practice/waybill`, so the lab tool is two folders up:

```bash
uv run ../../tools/lab.py check 14
```

## If your plan has the cloud agent: do it for real

Waybill has to be a repository of its own for the agent to work on it.

1. Copy `practice/waybill` to a new folder outside the course. In that
   folder, make it a repository with one commit, and create a private
   repository on GitHub from it:

   ```bash
   git init
   ```

   ```bash
   git add -A
   ```

   ```bash
   git commit -m "Waybill"
   ```

   ```bash
   gh repo create waybill-practice --private --source . --push
   ```

2. Add your setup steps file and push it to the default branch.
3. Create your issue with `gh issue create`, then assign it. Keep the
   quotes: PowerShell reads a bare `@name` as something else.

   ```bash
   gh issue edit 1 --add-assignee "@copilot"
   ```

4. Watch `gh agent-task list`. When the draft pull request arrives, review
   it as you did in Part C: the checkboxes first, with something run for
   each.
