# Quiz 12

**1. In a `-p` run, Copilot wants a tool no rule allows. What happens?**

<details><summary>Answer</summary>

The request is denied. Nobody is there to answer a prompt, so anything not
allowed by a rule (or by assisted approval) does not run.
</details>

**2. What does `--no-ask-user` change?**

<details><summary>Answer</summary>

Copilot may not pause to ask a clarifying question. It decides and continues,
or stops. It does not approve any tool.
</details>

**3. Why is `--deny-tool='shell(git push)'` worth adding when `git` was never
allowed?**

<details><summary>Answer</summary>

Deny wins over every allow. The rule still holds after someone widens the
allow list later, or adds `--allow-all`.
</details>

**4. A run reports "I couldn't show the suite passing: pytest was blocked".
What went wrong, and what do you change?**

<details><summary>Answer</summary>

The model chose `pytest`; only `uv run pytest` was allowed. The scoping
worked. Name the exact test command in the prompt or the instructions file.
</details>

**5. What are the three steps of the morning sign-off?**

<details><summary>Answer</summary>

Read the end of the transcript; read the diff (the expected files, then the
changes); run the check yourself.
</details>
