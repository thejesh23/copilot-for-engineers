# Quiz 08

**1. You want fewer prompts and still want to be asked about risky commands.
Which mode?**

<details><summary>Answer</summary>

Assisted (`/permissions assisted`). A model judges each request, approves the
ones it finds safe and passes the rest to you. It can be wrong; it is not a
security boundary.
</details>

**2. What is the smallest way to stop being asked about `uv run pytest`?**

<details><summary>Answer</summary>

Answer the prompt with "Yes, and don't ask again for this command in this
repo", or start with `--allow-tool='shell(uv:*)'`. One command, not
everything.
</details>

**3. What is the difference between autopilot and `--allow-all`?**

<details><summary>Answer</summary>

Autopilot is about continuing: the agent works through successive steps
without waiting for you. `--allow-all` is about approvals: no tool, path or
URL asks. Neither implies the other.
</details>

**4. `--max-ai-credits=15` is rejected. Why, and is the limit exact?**

<details><summary>Answer</summary>

The CLI accepts 30 at the least. And it is a soft cap: the session stops
near it, not on it.
</details>

**5. Why start a new session for an unrelated task?**

<details><summary>Answer</summary>

A session sends its history with every request. Old, unrelated context costs
credits and makes answers worse. `/new` or `/clear` starts clean.
</details>
