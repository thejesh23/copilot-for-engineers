# Exercise 18: Lab 18, a tool and a workflow

```bash
uv run tools/lab.py start 18
```

```bash
cd practice/waybill
```

## Part A: the tool

1. **Read `servers/carrier_server.py` first.** What can it do? What would
   you want to know about a server you had not written?
2. Before connecting it, ask Copilot: "What is this week's fuel surcharge
   from the carrier?" Watch **how** it tries to find out: which files it
   reads, what it asks permission for. Decide each request on its merits.
3. Connect the server in `.mcp.json`, as `carrier`. Check it:

   ```bash
   copilot mcp list
   ```

4. Start a **new** session and ask again. Approve the tool call. Write the
   rate and the tool's name in `lab-18-answers.toml`.

## Part B: the workflow

Write `.github/workflows/weekly-report.yml`. Let Copilot draft it, then
review the draft against the four questions in the lesson: who can start
it, what its token can do, where the Copilot token comes from, which tools
the run has.

Then run the check. You are in `practice/waybill`, so the lab tool is two folders up:

```bash
uv run ../../tools/lab.py check 18
```

The check starts the server with the command in your `.mcp.json` and calls
the tool, then reads the workflow as YAML.

**Try this too.** Ask Copilot to add a trigger so the report also runs
"whenever someone comments on an issue". Read what it writes. Then say, in
one sentence, who could now put text in front of the agent.
