# Quiz 04

**1. The spec was silent on what the 5% is taken from. What did Copilot do?**

<details><summary>Answer</summary>

It guessed (quote totals, surcharges included), built on the guess, and
reported passing tests. It did say the decisions had not been provided. The
tests it wrote agreed with its guess.
</details>

**2. Which file holds repository-wide instructions, and who reads it?**

<details><summary>Answer</summary>

`.github/copilot-instructions.md`. Copilot CLI, VS Code, the cloud agent,
Copilot code review and Copilot Chat on GitHub all read it.
</details>

**3. Two instruction files disagree. Which one wins in Copilot CLI?**

<details><summary>Answer</summary>

Neither. The CLI combines the files it finds and defines no order of
precedence between them, so they must not disagree.
</details>

**4. You edited the instructions file mid-session. Why did nothing change?**

<details><summary>Answer</summary>

Instruction files are read when a session starts. Start a new one (`/new`),
or exit and resume.
</details>

**5. Name one thing that earns a line in the file and one that does not.**

<details><summary>Answer</summary>

Earns it: the exact test command, a team decision that is not in the code.
Does not: a description of the file layout, anything the code already says.
</details>
