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

## Scene 2: It cannot know
visual: slide
title: The fuel surcharge is 12.5%. In the code.
bullets:
- The carrier changes it every week
- The real number is in their system
- Ask, and Copilot reads the code: 12.5

> Waybill's fuel surcharge is twelve and a half percent. In the code.

> The carrier changes it every week. The real number is in their system.

> Ask {Copilot|Co-pilot} for this week's rate, and it reads the code, and
> answers twelve and a half. Confidently. Wrongly. It cannot know what is
> not in reach.

## Scene 3: Connect it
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

> So give it a tool. {MCP|M C P}, the model context protocol. A server
> offers tools. This file connects one, for this project. A server called
> carrier.

> The command that starts it. A program, on your machine, running as you.
> So read it, before you connect it.

> And the tools you want from it. Just the one.

## Scene 4: The tool, used
visual: terminal
file: recordings/lab18-mcp-tool.txt
focus: 1-2 | 3-4 | 5-6
code:
```
> What is this week's fuel surcharge from the carrier, as a percentage? The code says
  12.5. Do not change any file. …
● carrier-fuel_surcharge()
  └ Fuel surcharge for 2026-W49: 1375 basis points (13.75%) …
● This week’s carrier fuel surcharge is **13.75%**. The code’s 12.5% rate is not current.
```

> The same question, with the server connected. What is this week's fuel
> surcharge? The code says twelve and a half.

> One tool call. Thirteen point seven five percent.

> And the answer. The code's rate is not current. It did not guess. It
> looked it up.

## Scene 5: Copilot in CI
visual: code
file: .github/workflows/weekly-report.yml
lang: text
focus: 1-3 | 4-5 | 6-8 | 9-10
code:
```
on:
  workflow_dispatch:
  schedule: [{cron: "30 6 * * 1"}]
permissions:
  contents: read
steps:
  - run: npm install -g @github/copilot
  - env: {COPILOT_GITHUB_TOKEN: "${{ secrets.COPILOT_TOKEN }}"}
    run: copilot -p "Summarise this week's commits ..." --no-ask-user
      --allow-tool='shell(git log), write(summary.md)'
```

> Now the other direction. {Copilot|Co-pilot} is a command, so it runs in a
> workflow. Read this one as a reviewer. Who can start it? A schedule, and
> you. Not an event that a stranger can cause.

> What can its token do? Read. Nothing else.

> Where does the {Copilot|Co-pilot} token come from? A secret. Never text in
> the file.

> And the run itself. No questions, and exactly two tools. Lesson twelve,
> in {YAML|yammel}.

## Scene 6: Review both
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

## Scene 7: Your turn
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
