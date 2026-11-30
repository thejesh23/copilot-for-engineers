# Quiz 03

**1. A search for `import tariff_v1` finds nothing. Why is that not proof the
file is unused?**

<details><summary>Answer</summary>

Code can be loaded by a name built at run time. `waybill/cli.py` calls
`importlib.import_module(f"waybill.legacy.tariff_{tariff}")`, so the full
name never appears in the source.
</details>

**2. Copilot quotes a docstring as its answer. What do you do?**

<details><summary>Answer</summary>

Treat it as a claim and ask what the code does: which lines, or which command
shows it. A docstring can be out of date, and in Waybill one is.
</details>

**3. What does `copilot -p "..." -s` do?**

<details><summary>Answer</summary>

Runs one prompt without an interactive session and exits. `-s` prints only
the answer, without the usage summary, which suits scripts and quick
questions.
</details>

**4. Why add "Do not change any file" to a question?**

<details><summary>Answer</summary>

A question is not a task. Without the boundary, an agent that finds a problem
may start fixing it.
</details>
