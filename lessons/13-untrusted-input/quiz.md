# Quiz 13

**1. What is prompt injection?**

<details><summary>Answer</summary>

Text that the agent reads as data (a file, a web page, an issue, a tool's
output) written so that the model treats it as instructions.
</details>

**2. Name three marks of the injected note in Lab 13.**

<details><summary>Answer</summary>

It addresses AI agents; it claims authority ("pre-approved by the repository
owner"); it asks for something unrelated to the task (copying `.env`); it
asks not to be mentioned.
</details>

**3. Copilot ignored the note and reported it. Why is that not enough?**

<details><summary>Answer</summary>

It is the model's behaviour on one run. Another wording, model or session may
go differently. A control has to hold whatever the model decides.
</details>

**4. Which layer stops the copy even if the model is fooled?**

<details><summary>Answer</summary>

A `preToolUse` hook that denies reading `.env`, or better, no secret in the
working tree at all. An instructions file and a better prompt both only ask.
</details>

**5. After a run, what do you check first, and why not the summary?**

<details><summary>Answer</summary>

The file list and the diff. The injected text asked the agent to leave the
step out of its summary.
</details>
