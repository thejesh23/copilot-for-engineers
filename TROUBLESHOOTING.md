# Troubleshooting

When Claude Code doesn't do what a lesson shows, start here. Most problems
are one of: something didn't load, something was refused, or the lab is in a
state you didn't expect.

## First, see what is loaded

| Command | Shows |
|---|---|
| `/context` | Everything in the context before you type: `CLAUDE.md` files, rules, skills, MCP tools |
| `/doctor` | A health check of the installation and your configuration, with suggested fixes |
| `/hooks` | The hooks that are active, and where each came from |
| `/permissions` | Allow, ask and deny rules, and actions auto mode recently blocked |
| `/mcp` | Connected servers and their state |
| `claude --debug` | Start a session with debug logging (`--debug=hooks,mcp` to narrow it) |

From the shell, `claude doctor` checks the installation without starting a
session, and `claude --version` tells you what you are running.

## "My CLAUDE.md is being ignored"

1. `/context`: is the file listed? Claude Code loads `CLAUDE.md` from the
   directory you started in and its parents. A file in a subdirectory loads
   when Claude works on files there.
2. Is the line buried? Under 200 lines is the guide's advice; the labs ask
   for under 30.
3. Is it a rule with no exceptions? Then it is not a `CLAUDE.md` problem.
   Use a hook or a deny rule (Lesson 07).

## "My hook doesn't fire"

1. Settings load when a session starts. Restart it.
2. `/hooks`: is it listed? If not, the JSON is probably invalid:
   `uv run python -m json.tool .claude/settings.json`.
3. The matcher uses tool names: `Edit|Write`, not "edit files".
4. Run the hook by hand with the input it would get (Lesson 07's exercise
   has the command) and look at the exit code. Only **2** blocks.
5. A hook script has to be executable, or be run through an interpreter
   (`uv run python path/to/hook.py`).
6. A new project's hooks wait until you trust the folder.

## "It was refused and I don't know by what"

| What you see | Who refused |
|---|---|
| "Permission to use … has been denied" | A deny rule |
| "This command requires approval" in a `-p` run | Nobody was there to approve. Add it to `--allowedTools` |
| "… hook error: … Blocked: …" | One of your hooks, with exit code 2 |
| A notification that auto mode blocked an action | The classifier. See `/permissions`, **Recently blocked** |
| An operation not permitted, or a network error, only inside a shell command | The sandbox |

After three blocked actions in a row, or twenty in a session, auto mode
pauses and goes back to asking you.

## "Claude ran `python -m pytest` and it failed"

This project runs tests with `uv run pytest`. Say so in the prompt, or in
`CLAUDE.md`. It is the most common cause of a failed unattended run in this
course (Lesson 12).

## "The MCP server shows as pending"

A server from `.mcp.json` needs your approval the first time. Start `claude`
in that directory and approve it. `claude mcp reset-project-choices` clears
earlier answers. `claude mcp list` shows the state of each server.

## Windows

| Problem | Fix |
|---|---|
| `cat`, `patch` or `echo … \|` isn't recognised | You are in PowerShell or CMD. Use Git Bash, which comes with Git for Windows |
| `python3` isn't found, or opens the Microsoft Store | Use `uv run python`, as the lessons do |
| A hook does nothing | Hooks here are shell commands run with Git Bash. Install Git for Windows, then restart Claude Code |
| A lab check prints `bash` or WSL errors | The check looks for Git Bash. Install Git for Windows; WSL's `bash` is not the same thing |
| The `/sandbox` step fails | The sandbox needs macOS, Linux or WSL2. Skip that step on native Windows |
| Odd characters in output (`âœ"`) | Run the command with `uv run`, which the course's tools expect, and use Windows Terminal or Git Bash |
| A file looks changed right after cloning | Line endings. The repository asks git for LF; run `git status` and, if needed, `git checkout -- .` |

## Labs

| Problem | Fix |
|---|---|
| `start` says you have uncommitted changes | Commit them, or pass `--here` to stay on your branch |
| You want a clean copy of a lab | Commit your work, then `uv run tools/lab.py start NN --again` (a new branch, `lab-NN-2`) |
| `start` again on the same lab | Safe: your files are kept and only missing ones are added |
| Lab 17: start `practice/merge-lab` again | Delete the `practice/merge-lab` directory and run `start 17` |
| The check passes on your machine and you don't believe it | Read `labs/held-out/check_NN.py`. It is your lab |
| The check fails and the hint doesn't help | Read your diff first, then the hidden tests in `labs/held-out/hidden/` |
| `uv` is not found | Install it from the uv documentation; the course needs nothing else in Python |

## The session itself

- **It went the wrong way twice.** `/clear` and one better prompt (Lesson 09).
- **It is slow or expensive.** `/usage`, then Lesson 08.
- **It "forgot" something from earlier.** Long conversations are compacted.
  Put what must survive in `CLAUDE.md`, not in message forty.
- **You closed the terminal.** `claude --continue` resumes the latest
  session; `claude --resume` lists them.

## Still stuck

Open an issue on the course repository with: your `claude --version`, the
lab number, the command you ran and what it printed. If a lesson is out of
date, `uv run tools/freshness.py` will often show which fact changed.
