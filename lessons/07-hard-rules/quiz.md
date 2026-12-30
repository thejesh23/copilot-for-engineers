# Quiz 07

**1. `--allow-all` is on, and `--deny-tool='shell(git push)'` is set. Can
Copilot push?**

<details><summary>Answer</summary>

No. Deny rules win over every allow, including `--allow-all` and `--yolo`.
</details>

**2. `--deny-tool='read(.env)'` is set. Copilot runs `cat .env`. What
happens, and why?**

<details><summary>Answer</summary>

The rule does not apply. A rule with a path covers the built-in file tools;
`cat` is a shell command. Stopping it takes a shell rule or a hook that reads the
command.
</details>

**3. Your hook checks `toolArgs.path`. A GPT model edits the price list
anyway. How?**

<details><summary>Answer</summary>

GPT models edit with `apply_patch`, whose `toolArgs` is the patch text, not
an object with a `path`. The file is named on a line like
`*** Update File: data/tariffs/2026.csv`.
</details>

**4. A `preToolUse` hook crashes. Another takes 40 seconds. What happens to
each tool call?**

<details><summary>Answer</summary>

The crash denies the call: a command hook that exits non-zero fails closed.
The slow one is killed at the timeout (30 seconds by default) and the call
goes ahead: timeouts fail open.
</details>

**5. Where does a rule that must hold for everyone in the repository go?**

<details><summary>Answer</summary>

In a hook under `.github/hooks/`, committed with the code. A `--deny-tool`
flag lasts for one run on one machine.
</details>
