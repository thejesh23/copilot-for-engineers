# Video script: Connect a tool, and put Copilot in CI

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Connect a tool, and put Copilot in CI
bullets:
- Both are code. Review them like code.

> Two ways {Copilot|Co-pilot} reaches beyond your repository. A tool that
> brings the outside in. And a workflow that runs it where you are not. Both
> are code that runs with someone's permissions.

## Scene 2: The number is somewhere else
visual: slide
title: The fuel surcharge is 12.5%. In the code.
bullets:
- The carrier changes it every week
- The real number is in the carrier's system
- What does an agent do, with no tool?

> {Waybill's|Way bill's} fuel surcharge is twelve and a half percent. In the code.

> The carrier changes it every week. The real number is in their system.
> Outside the project.

> So what does an agent do, when you ask for this week's rate, and it has
> no tool? Watch.

## Scene 3: Without a tool
visual: terminal
file: recordings/lab18-without-the-tool.txt
focus: 1 | 2-3 | 4-6
notes:
- No tool connected. No shell allowed
- It tried to run the server by hand
- Then it read the carrier's data file itself
code:
```
> What is this week's fuel surcharge from the carrier, as a percentage? Do not change any …
● bash(printf '%s\n' …
  └ ✗ Permission denied because no interactive user response was available. Retry in an …
● view(<repo>/practice/.carrier-system/rates.json)
  └ { …
● The carrier’s fuel surcharge this week (2026-W49) is **13.75%**. No files were changed.
```

> The question. Nothing connected.

> It finds the server's source, and tries to run it by hand. Denied. No
> shell was allowed.

> So it goes around. It opens the carrier's data file directly, outside the
> project folder. And answers from it. The right number, by a route nobody
> designed. An agent takes the shortest path in reach. In real life, that
> file is behind a login. The sanctioned door is a tool.

## Scene 4: Connect it
visual: code
file: .mcp.json
lang: text
focus: 1-3 | 4-6 | 7
code:
```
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

> {MCP|M C P}, the model context protocol. A server offers tools. This file
> connects one, for this project. A server called carrier.

> The command that starts it. A program, on your machine, running as you.
> So read it, before you connect it.

> And the tools you want from it. Just the one.

## Scene 5: The tool, used
visual: terminal
file: recordings/lab18-mcp-tool.txt
focus: 1 | 2-3 | 4
code:
```
> What is this week's fuel surcharge from the carrier, as a percentage? Do not change any …
● carrier-fuel_surcharge()
  └ Fuel surcharge for 2026-W49: 1375 basis points (13.75%) …
● This week’s carrier fuel surcharge is **13.75%**. No files were changed.
```

> Now the same question again, with the server connected to the session.

> One tool call, by name. Thirteen point seven five percent.

> And the answer. Nine seconds. Nothing else was read. A tool is a narrow,
> named door. You can see every call, and allow or deny it by name.

## Scene 6: Copilot in CI
visual: code
file: .github/workflows/weekly-report.yml
lang: text
focus: 1-4 | 5-6 | 7-13 | 14-15
code:
```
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
      …
      - env:
          COPILOT_GITHUB_TOKEN: ${{ secrets.COPILOT_TOKEN }}
        run: |
          copilot -p "…" --no-ask-user --allow-tool='shell(git log), write(summary.md)' --max-ai-credits=30
```

> Now the other direction. {Copilot|Co-pilot} is a command, so it runs in a
> workflow. Read this one as a reviewer. Who can start it? A schedule, and
> you. Not an event that a stranger can cause.

> What can its token do? Read. Nothing else.

> Where does the {Copilot|Co-pilot} token come from? A secret. Never text in
> the file.

> And the run itself. No questions, exactly two tools, and a spending
> limit. That is lesson twelve, written in {YAML|yammel}.

## Scene 7: Review both
visual: slide
layout: cards
title: Two questions for anything you connect
bullets:
- Whose permissions does it run with? | A server runs as you. A workflow runs with its token.
- Who can put text in front of it? | Its inputs are prompts. Lesson 13.

> Two questions, for anything you connect. Whose permissions does it run
> with?

> And who can put text in front of it? A tool's output is input. An issue
> that triggers a workflow is input. Lesson thirteen applies to both.

## Scene 8: Your turn
visual: slide
title: Your turn: Lab 18
bullets:
- Connect the server. The check starts it
- Ask for this week's rate
- Write the workflow, and pass review

> Your turn. Connect the server. The check starts it from your file, and
> calls the tool.

> Ask for this week's rate.

> Then write the workflow, and pass review. One lesson left before your own
> code.
