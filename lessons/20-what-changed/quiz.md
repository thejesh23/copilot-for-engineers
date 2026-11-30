# Quiz 20

**1. A lesson shows a flag your version does not have. What do you do?**

<details><summary>Answer</summary>

Trust your screen: `copilot --help`, `copilot help permissions` and `/help`
describe the version you run. Then check this lesson for what changed.
</details>

**2. How does the course know which of its claims a new release broke?**

<details><summary>Answer</summary>

Every version-sensitive claim is in `course-facts.toml` with its source and a
text to look for. `tools/freshness.py` checks each against the documentation
or the installed CLI's own help.
</details>

**3. What replaced premium requests, and when?**

<details><summary>Answer</summary>

AI credits, on 1 June 2026: usage is measured in tokens, priced by model.
</details>
