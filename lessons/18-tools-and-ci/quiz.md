# Quiz 18

**1. Without the tool, Copilot answers "12.5%". Why, and what is wrong with
that?**

<details><summary>Answer</summary>

It read the constant in the code. The real rate lives in the carrier's
system and changes weekly; Copilot cannot know what is not in reach, and a
confident answer from stale code is worse than "I don't know".
</details>

**2. Where does Copilot CLI read a project's MCP servers from?**

<details><summary>Answer</summary>

`.mcp.json` (in the working directory, up to the repository root) or
`.github/mcp.json`. Not `.vscode/mcp.json`, which is VS Code's and uses a
different top-level key.
</details>

**3. Why read an MCP server's source before connecting it?**

<details><summary>Answer</summary>

A local server is a program running with your permissions: it can read your
files and use the network. Its tool output is also input to the model.
</details>

**4. A workflow that runs Copilot is triggered by `issue_comment`. What is
the risk?**

<details><summary>Answer</summary>

Anyone who can comment can put text in front of the agent: prompt injection
with the workflow's token behind it. Start agent workflows from `schedule`
or `workflow_dispatch`.
</details>

**5. Name two things the workflow's Copilot step needs, from Lesson 12.**

<details><summary>Answer</summary>

`--no-ask-user`, and `--allow-tool` with exactly the tools the job needs. No
`--allow-all`.
</details>
