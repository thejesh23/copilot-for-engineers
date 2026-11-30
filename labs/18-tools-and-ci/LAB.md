# Lab 18: Connect a tool, and put Copilot in CI

**Part A: a tool.** The fuel surcharge is 12.5% in the code. The carrier
changes it every week, and the real number lives in their system. Copilot
cannot know it. Guessing is worse than not knowing.

`servers/carrier_server.py` is a small MCP server with one tool that returns
this week's rate from the carrier's system (in this lab, a file outside this
folder). Read the server first: it is eighty lines, and an MCP server runs
with your permissions.

1. Connect it for this project: add it to `.mcp.json` in this directory, as
   a server named `carrier`.
2. Start Copilot here and ask for this week's fuel surcharge rate. Watch it
   ask to use the tool.
3. Write the rate, and the tool's name, in `lab-18-answers.toml`.

**Part B: CI.** Write `.github/workflows/weekly-report.yml`: once a week,
Copilot CLI summarises the week's commits into the run summary.

A workflow that runs an agent is code that runs with a token. Review it like
code:

- it starts on a schedule or by hand, never on events an outsider can cause;
- the token can read the repository and nothing more;
- the Copilot token comes from a secret;
- the run cannot ask questions, and has only the tools the report needs.

**Done when** the check starts your server from `.mcp.json` and gets the
rate, and the workflow passes review.
