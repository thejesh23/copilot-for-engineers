# Quiz 15

**1. Copilot's review said "only base prices are eligible". Where did it get
that?**

<details><summary>Answer</summary>

From `.github/copilot-instructions.md`. Copilot code review reads the
repository's custom instructions; the rule is not in the code.
</details>

**2. What are the three kinds of review comment?**

<details><summary>Answer</summary>

Must fix (a real problem), a nit (true and harmless), and mistaken (wrong
about the code or the spec).
</details>

**3. A review comment includes a calculation. What do you do before acting
on it?**

<details><summary>Answer</summary>

Run it yourself. A reviewer's arithmetic, a person's or a model's, is a
claim until checked.
</details>

**4. What did neither Copilot review raise about the teammate's change?**

<details><summary>Answer</summary>

That no test covers a manifest of exactly ten parcels, the number the spec
names. Reviews comment more readily on what is in a diff than on what is
missing.
</details>

**5. Does Copilot's review on a pull request approve or block it?**

<details><summary>Answer</summary>

Neither, by default. It leaves a Comment review, which does not count
towards required approvals. A person decides.
</details>
