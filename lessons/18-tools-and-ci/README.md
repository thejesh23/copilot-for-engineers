# Lesson 18: Connect a tool, and put Copilot in CI

**Time:** 3 minute video · 45 minute lab
**Lab:** `uv run tools/lab.py start 18`

Two ways Copilot reaches beyond your repository: a tool that brings the
outside in, and a workflow that runs Copilot where you are not. Both are
code that runs with someone's permissions. Review them like code.

## A tool: MCP

Waybill's fuel surcharge is 12.5% in the code. The carrier changes it every
week, and the real number lives in the carrier's system. In this lab that
system is a file that `lab.py start 18` puts outside the project folder; in
real life it is a service behind a network and a login.

**What an agent does without a tool.**
[`recordings/lab18-without-the-tool.txt`](../../recordings/lab18-without-the-tool.txt):
asked for this week's rate, Copilot read the project, found the server's
source, tried to run the server by hand (denied: no shell was allowed), then
opened the carrier's data file directly, outside the project folder, and
answered from it. The right number, by a route nobody designed.

Two things to take from that. An agent goes to an answer by the shortest
path in reach, and reach was wider than the folder it started in. And in
real life that path would not exist: the number would be behind the
carrier's login. The sanctioned way to it is a tool.

The Model Context Protocol (MCP) gives a model tools: small functions with a
name, a description and typed arguments, served by a program you start. The
lab has one, eighty lines long, with one tool: `fuel_surcharge`. A tool is a
narrow, named door: you can see every call, allow or deny it by name, and
put the checks inside it.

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

- `.mcp.json` and `.github/mcp.json` are both project files, read from the
  folder you start in up to the repository root. Where a folder has both,
  `.github/mcp.json` is ignored. `~/.copilot/mcp-config.json` is yours
  everywhere.
- Project servers load only in a folder you trusted. A `-p` run in a folder
  you have not trusted skips them; `--trust-folder` trusts it for that run.
- Copilot asks before it calls an MCP tool, like any other. To allow one:
  `--allow-tool='carrier(fuel_surcharge)'`.
- `copilot mcp list`, and `/mcp` in a session, show what is connected.

[`recordings/lab18-mcp-tool.txt`](../../recordings/lab18-mcp-tool.txt): the
same question with the server connected. One tool call, by name, and the
answer: 13.75%. Nine seconds, and nothing else was read.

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
          copilot -p "Summarise this week's commits from git log in at most ten bullet points. Write them to summary.md." --no-ask-user --allow-tool='shell(git log), write(summary.md)' --max-ai-credits=30
          cat summary.md >> "$GITHUB_STEP_SUMMARY"
```

Read it as a reviewer:

| Line | The question |
|---|---|
| `on:` | Who can start this? `schedule` and `workflow_dispatch`: you. `pull_request_target`, `issues`, `issue_comment`: anyone who can write text on your repository, and that text reaches your agent (Lesson 13) |
| `permissions:` | What can the job's token do? `contents: read`. Without the block, it may get the repository default, which can be write |
| `COPILOT_GITHUB_TOKEN` | Where does it come from? A secret: a fine-grained token with the "Copilot Requests" permission. Never text in the file. In an organization's repository the built-in `GITHUB_TOKEN` can be used instead, if the owner allows it |
| `--no-ask-user`, `--allow-tool=…`, `--max-ai-credits` | Lesson 12: nobody is there, so the two things the job needs and nothing else, and a limit on what a run in circles can spend |

GitHub's own advice for automation is to prefer its Agentic Workflows, which
wrap these guardrails. The reading above applies to either.

## In VS Code

Each place has its own MCP configuration:

- **Copilot CLI:** `.mcp.json` (or `.github/mcp.json`), as above.
- **VS Code:** its documentation now names the same workspace-root
  `.mcp.json`, with `mcpServers`, as the file to use for Copilot sessions.
  The older `.vscode/mcp.json`, whose top-level key is `servers`, belongs to
  an editor-managed format VS Code calls deprecated. Copilot CLI does not
  read that file.
- **The cloud agent and Copilot code review:** neither file. Their servers
  are set by a repository administrator on GitHub, in the repository's
  Settings, under Copilot, MCP servers.

## Your turn

```bash
uv run tools/lab.py start 18
```

Then do the [exercise](exercise.md).
