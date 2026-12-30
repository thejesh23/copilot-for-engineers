# Exercise 11: Lab 11, a skill and a reviewer

```bash
uv run tools/lab.py start 11
```

```bash
cd practice/waybill
```

1. **The skill.** Create `.github/skills/release-notes/SKILL.md`. Write the
   description yourself: it decides whether Copilot ever loads the skill. Let
   Copilot draft the steps, then cut them to what a new teammate would need.

   ```bash
   copilot skill list
   ```

2. **The agent.** Create `.github/agents/reviewer.agent.md` with a
   `description` and `tools: ["read", "search"]`.
3. Run the check. You are in `practice/waybill`, so the lab tool is two folders up:

   ```bash
   uv run ../../tools/lab.py check 11
   ```

4. **Use them.** Get Lab 06's changes into this lab:

   ```bash
   uv run ../../tools/lab.py start 06 --files-only
   ```

   Then:

   ```bash
   copilot --agent reviewer -p "Review review/C.diff against the request in review/C.task.md"
   ```

   Ask the reviewer to fix what it found. What happens?

**Notice** what your skill does here, where there is no tag: the course
repository has never had a release, so `git describe --tags` fails. A
procedure needs a line for that case too.

**Notice** whether Copilot loads your skill when you ask for "release notes"
and when you ask "what changed since the last release". If it does not,
rewrite the description, not the prompt.
