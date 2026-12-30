# Exercise 08: Lab 08, ten situations

```bash
uv run tools/lab.py start 08
```

Open `practice/waybill/lab-08-choices.toml`. Each question lists its
options. Pick one.

You don't need Copilot for this lab. You do need to look things up:

```bash
copilot help permissions
```

```bash
copilot --help
```

and `/help` inside a session.

Then run the check. This lab never left the repository root:

```bash
uv run tools/lab.py check 08
```

**Do this once, for real.** Start a session in `practice/waybill` and:

1. Ask for the tests to be run. At the prompt, choose "Yes, and don't ask
   again for this command in this repo". Ask again. No prompt.
2. Type `/permissions` and read the three modes.
3. Type `/usage`, then `/context`. What takes the most room?
4. Type `/reset-allowed-tools`. The approval you saved in step 1 is gone.
