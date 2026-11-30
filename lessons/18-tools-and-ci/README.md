# Lesson 18: Connect a tool, and put Copilot in CI

**Time:** 3 minute video · 45 minute lab
**Lab:** `uv run tools/lab.py start 18`

Two ways Copilot reaches beyond your repository: a tool that brings the
outside in, and a workflow that runs Copilot where you are not. Both are
code that runs with someone's permissions. Review them like code.

## A tool: MCP

Waybill's fuel surcharge is 12.5% in the code. The carrier changes it every
week. Ask Copilot for this week's rate and it will read the code and answer
12.5, confidently and wrongly. It cannot know what is not in reach.

The Model Context Protocol (MCP) gives a model tools: small functions with a
name, a description and typed arguments, served by a program you start. The
lab has one, seventy lines long, with one tool: `fuel_surcharge`.

Connect it for the project, in `.mcp.json` in the folder you start Copilot
in:

```json
{
  "mcpServers": {
    "carrier": {
      "type": "local",
      "command": "uv",
      "args": ["run", "--no-project", "python", "servers/carrier_server.py"],
      "tools": ["fuel_surcharge"]
    }
  }
}
```

- `.mcp.json` is for this checkout; `.github/mcp.json` is the one you commit
  to share. `~/.copilot/mcp-config.json` is yours everywhere.
- Project servers load only in a folder you trusted. A `-p` run needs
  `--trust-folder`.
- Copilot asks before it calls an MCP tool, like any other. To allow one:
  `--allow-tool='carrier(fuel_surcharge)'`.
- `copilot mcp list`, and `/mcp` in a session, show what is connected.

[`recordings/lab18-mcp-tool.txt`](../../recordings/lab18-mcp-tool.txt): one
question, one tool call, 13.75%. And the answer adds: "The code's 12.5% rate
is not current."

**Review a server before you connect it.** It is a program running as you:
it can read your files and reach the network. Read the lab's server; for a
server from the internet, read its source or don't run it. And list only the
tools you need in `tools`: every tool's description is sent with every
request.

## Copilot in CI

Copilot CLI is a command, so it runs in GitHub Actions like any command:

```yaml
name: Weekly report
on:
  workflow_dispatch:
  schedule:
    - cron: "30 6 * * 1"
permissions:
  contents: read
jobs:
  report:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with: { fetch-depth: 0 }
      - run: npm install -g @github/copilot
      - env:
          COPILOT_GITHUB_TOKEN: ${{ secrets.COPILOT_TOKEN }}
        run: |
          copilot -p "Summarise this week's commits from git log in at most ten bullet points. Write them to summary.md." --no-ask-user --allow-tool='shell(git log), write(summary.md)'
          cat summary.md >> "$GITHUB_STEP_SUMMARY"
```

Read it as a reviewer:

| Line | The question |
|---|---|
| `on:` | Who can start this? `schedule` and `workflow_dispatch`: you. `pull_request_target`, `issues`, `issue_comment`: anyone who can write text on your repository, and that text reaches your agent (Lesson 13) |
| `permissions:` | What can the job's token do? `contents: read`. Without the block, it may get the repository default, which can be write |
| `COPILOT_GITHUB_TOKEN` | Where does it come from? A secret: a fine-grained token with the "Copilot Requests" permission. Never text in the file. In an organization's repository the built-in `GITHUB_TOKEN` can be used instead, if the owner allows it |
| `--no-ask-user`, `--allow-tool=…` | Lesson 12: nobody is there, so exactly the tools the job needs |

GitHub's own advice for automation is to prefer its Agentic Workflows, which
wrap these guardrails. The reading above applies to either.

## In VS Code

VS Code reads MCP servers from `.vscode/mcp.json`, whose top-level key is
`servers`, not `mcpServers`. Copilot CLI does not read that file. If your
team uses both, keep both files, or use `.github/mcp.json` for the CLI and
the cloud agent.

## Your turn

```bash
uv run tools/lab.py start 18
```

Then do the [exercise](exercise.md).
