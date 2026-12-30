# Troubleshooting

When something doesn't behave as a lesson shows. Copilot changes often: the
first thing to check is always your version (`copilot --version`) against
[Lesson 20](lessons/20-what-changed/).

## 1. `copilot: command not found`

Install it, then open a new terminal:

```bash
npm install -g @github/copilot
```

On Windows `winget install GitHub.Copilot` also works; on macOS and Linux
`brew install --cask copilot-cli`. npm needs a current Node.js.

## 2. It asks me to log in, or says I have no access

Run `copilot`, then `/login`. Copilot Free has to be turned on once for your
account at github.com/copilot. If your account belongs to an organization
that manages Copilot, its administrator may have turned the CLI off.

## 3. "model … is not accessible", or a run ends at once with an error

Seen on the recording day when automatic model selection picked a model that
Copilot's own endpoint refused. Run the prompt again. On a paid plan, pick a
model with `/model`.

## 4. I ran out of AI credits

Copilot Free has a monthly allowance; it resets on the first of the month.
`/usage` shows what a session cost. The labs are small: the course's
recorded runs cost under one credit each on a light model. The model decides
most of the cost, and on Copilot Free it is chosen for you, so watch `/usage`. Start a new session per lab (`/new`), and do
Labs 03, 06, 08, 10 and 14's review by reading: they need little or no
Copilot.

## 5. `uv: command not found`

Install uv from <https://docs.astral.sh/uv/>. On Windows:
`winget install astral-sh.uv`. Open a new terminal afterwards.

## 6. `lab.py start` says I have uncommitted changes

That is the last lab's work. Keep it on that lab's branch:

```bash
git add -A
```

```bash
git commit -m "Lab work"
```

then start the next lab. Each lab has its own branch, made from `main`.

## 7. `lab.py start` printed "(not committed: set git's user.name…)"

git does not know who you are yet:

```bash
git config --global user.name "Your Name"
```

```bash
git config --global user.email "you@example.com"
```

The lab still works; you just lose the tidy `git diff`.

## 8. Copilot does not follow my instructions file

- Is it where Copilot looks? Run `copilot instruction list` in
  `practice/waybill`.
- Did you start a new session after editing it? Instructions are read when a
  session starts.
- In VS Code, did you open the folder `practice/waybill`? Run **Chat: Open
  Customizations** and check that your file is in the list. VS Code looks
  above the folder you opened only when
  `chat.useCustomizationsInParentRepositories` is on.

## 9. My hook does nothing

- Repository hooks load only in a folder you trusted. An interactive session
  asks on first launch; a `-p` run in a folder you have not trusted skips
  them unless you pass `--trust-folder`.
- On Windows, an entry with only `"bash"` runs in bash, so it needs bash on
  that machine. Use `"command"`, or add `"powershell"`.
- `/env` in a session lists the hooks that loaded.
- The file must be valid JSON with `"version": 1`. Copilot prints
  `! Invalid hook configuration` when it skips a file.
- Test the script by hand: it reads one JSON object on standard input.

## 10. My hook blocks everything

A `preToolUse` command hook that exits non-zero denies the call. A Python
exception is a non-zero exit. Feed it the input by hand and read the error.
Remember that for `apply_patch` the `toolArgs` value is text, not an object.

## 11. The MCP server does not show up

`copilot mcp list` in `practice/waybill`. Project servers come from
`.mcp.json` or `.github/mcp.json` in a trusted folder; when a folder has
both, `.github/mcp.json` is ignored. `.vscode/mcp.json` is a different file
with a different top-level key, and the CLI does not read it.

## 12. A check says "not yet" and I think it is wrong

Read the hint: it names what it tried. The checks are in
`labs/held-out/check_NN.py`, with a reference solution beside them. If you
still think the check is wrong, open an issue on the course repository with
the lab number and the output. A wrong check is a bug in the course.

## 13. Windows

Copilot CLI is supported in PowerShell and in WSL. The lab tool and every
check run in PowerShell in this repository's CI, and the other commands are
written to work there. Keep the quotes in `"@copilot"`: PowerShell reads a
bare `@name` as something else and passes nothing. `$LASTEXITCODE` holds
the last exit code (bash: `$?`). If a path with a backslash appears where a
lesson shows a slash, that is expected.

## 14. A lesson shows a command or flag that my version does not have

Trust your screen. `copilot --help`, `copilot help permissions` and `/help`
describe the version you have. Then tell the course: an issue with the
lesson number is enough.

## 15. `uv run tools/lab.py` says "Failed to spawn" or "No such file"

You are not in the repository root. From `practice/waybill` the lab tool is
two folders up:

```bash
uv run ../../tools/lab.py check 02
```
