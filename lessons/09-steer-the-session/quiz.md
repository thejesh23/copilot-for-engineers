# Quiz 09

**1. You type a prompt while Copilot is working. What happens to it?**

<details><summary>Answer</summary>

It is treated as steering and taken into the current task. `Ctrl+Q` (or
`Ctrl+Enter`) queues it instead, to run when the current task finishes.
</details>

**2. What does `/rewind` restore, and what is the catch?**

<details><summary>Answer</summary>

The conversation, and if you choose, the files Copilot changed, to the state
before a prompt you pick. It cannot be undone: later turns are gone. It skips
files you edited yourself since.
</details>

**3. Why write golden tests before a refactor, and commit them?**

<details><summary>Answer</summary>

They record what the code does today, so any change in behaviour shows up as
a failure. The commit is the point to go back to.
</details>

**4. A refactoring step turns a golden test red. What now?**

<details><summary>Answer</summary>

Go back to the last green commit and take a smaller step. Do not edit the
golden test to match, and do not patch forward.
</details>

**5. How does the lab check find out whether golden tests really compare
output?**

<details><summary>Answer</summary>

It changes one word in a copy of the summary code and runs them. If they
still pass, they are not pinning the output.
</details>
