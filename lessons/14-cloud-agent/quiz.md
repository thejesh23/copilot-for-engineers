# Quiz 14

**1. Why does an issue for the cloud agent need a checklist of what done
looks like?**

<details><summary>Answer</summary>

Nobody is there to answer questions while it works. The checklist is what it
works towards, and what you review against.
</details>

**2. What has to be true of the setup steps file for Copilot to use it?**

<details><summary>Answer</summary>

It is `.github/workflows/copilot-setup-steps.yml`, on the default branch,
with a single job named exactly `copilot-setup-steps`.
</details>

**3. The agent reports "66 passed". The pull request shows no checks. What
does that mean?**

<details><summary>Answer</summary>

The tests ran in the agent's own machine. The repository's workflows do not
run on its pull request until a person with write access approves them, so
nothing independent has confirmed the result yet.
</details>

**4. Name two things the cloud agent cannot do.**

<details><summary>Answer</summary>

Push to any branch but its own; mark its pull request ready for review;
approve it; merge it; run workflows without a person's approval.
</details>

**5. How do you ask the agent to change its pull request?**

<details><summary>Answer</summary>

Mention `@copilot` in a comment on the pull request (batch several in one
review), or push commits to its branch yourself.
</details>
