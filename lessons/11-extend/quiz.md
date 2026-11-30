# Quiz 11

**1. An instruction and a skill both hold text for Copilot. When is each
read?**

<details><summary>Answer</summary>

An instructions file is read in every session. A skill is read only when a
task matches its description; until then Copilot sees just the name and the
description.
</details>

**2. Which part of a skill decides whether it is used?**

<details><summary>Answer</summary>

The `description` in its front matter. Say what the skill does and when to
use it.
</details>

**3. A custom agent has no `tools` property. What can it do?**

<details><summary>Answer</summary>

Everything: it defaults to all tools. To make it read-only, list only what it
needs, such as `tools: ["read", "search"]`.
</details>

**4. Why should a reviewer agent be unable to edit?**

<details><summary>Answer</summary>

A reviewer that fixes what it finds produces a second unreviewed change, and
stops being an independent opinion. The author decides what to do with a
finding.
</details>

**5. What is the trigger for adding a skill?**

<details><summary>Answer</summary>

You explained the same procedure to Copilot a second time.
</details>
