# Exercise 10: Lab 10, the pull request

```bash
uv run tools/lab.py start 10
```

```bash
cd practice/waybill
```

The change is your fix from Lab 05 (`git diff main lab-05 -- .` shows it
from here, if you committed there). The bug report was issue #27.

1. Ask Copilot to draft a pull request description into `lab-10-pr.md`: a
   title on the first line, then the body. Give it the diff and the issue.
2. Edit the draft:
   - Is the problem described the way the depot described it?
   - Is every claim one you checked? Run the tests and write the real number.
   - Cut every word that a reviewer would skip.
   - One line on how AI was used.
3. Run the check. You are in `practice/waybill`, so the lab tool is two folders up:

   ```bash
   uv run ../../tools/lab.py check 10
   ```

The check looks for the four things, a sensible length, and a short list of
filler phrases. It cannot tell whether your claims are true. That part is
you.

**Try this too.** Open a real pull request on your own fork of the course
repository, from your `lab-05` branch, with `gh pr create`. Read it on GitHub
as if a stranger had sent it. Then close it.
