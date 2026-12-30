# Lesson 02: The loop: your first fix in code you didn't write

**Time:** 3 minute video · 20 minute lab
**Lab:** `uv run tools/lab.py start 02`

Copilot in agent mode is a loop around a model. The model decides; tools act;
each result feeds the next decision.

1. **Gather context.** Read files, search, run a command to see what happens.
2. **Take action.** Edit a file, run a command.
3. **Verify.** Run the tests, read the output.

Then again, until the task is done or you stop it. You are part of the loop:
you can interrupt at any point.

Two words matter for the rest of the course:

- **The model** reasons. On Copilot it may be one of several: on Copilot Free
  an automatic choice is made for you, and paid plans can pick. The header of
  each recording says which model ran.
- **The harness** is everything around the model: Copilot CLI, or agent mode
  in your editor. The tools, the permission prompts, the hooks, the settings.
  The harness does what it is configured to do, every time. The model usually
  does what you asked.

## Watch one run

[`recordings/lab02-first-fix.txt`](../../recordings/lab02-first-fix.txt) is a
real run of this lab. The prompt was one sentence:

```text
Read LAB.md and do what it asks. When you are done, show me the test output as evidence.
```

Every Copilot CLI recording in this course was made the same way:
`copilot -p` (one run, nobody answering prompts), an empty configuration
directory, and the flags printed in the file's header, usually a short list
of allowed tools. (The two recordings from GitHub, the cloud agent's session
and the pull request review, say in their headers how they were made.) Here: file edits, and commands that start with `uv`. So
when a recording shows a tool being refused, that is those flags at work. In
your own interactive session Copilot would have asked you.

Read the transcript and find the three phases. Notice:

- It guessed that the code is under `src/`, found nothing, and looked again.
  Wrong guesses are normal; the loop corrects them.
- It ran the failing test before it changed anything.
- It did more than the test asked. The test has one example, `1.5kg`. The fix
  also accepts grams.
- It ended with evidence: the command and its output.

## The same prompt, another day

[`recordings/lab02-kg-only.txt`](../../recordings/lab02-kg-only.txt) is the
same prompt, the same model, the same lab. That run handled kilograms and
nothing else. Its report says "43 passed", and that is true. The held-out
check said:

```text
✘ Held-out cases pass (other units and spacing; bad input still rejected)
    E               ValueError: not a weight: '750g'
Lab 02: not yet (2/3)
```

Both reports sound equally sure. That is the whole problem, and the reason
for the check.

## Where sessions start

An interactive session asks before it edits a file or runs a command that
could change something. You answer **Yes**, **Yes, and don't ask again for
this command in this repo**, or **No, and tell Copilot what to do
differently**. Lesson 08 covers when to change that.

## In VS Code

Open the Chat view and choose **Agent** in the agents dropdown. Copilot
streams its edits into the editor, and asks before it runs a terminal
command. Review each edit as it appears, and keep or undo it. The lab and the
check are the same.

## Your turn

```bash
uv run tools/lab.py start 02
```

```bash
cd practice/waybill
```

```bash
copilot
```

Then do the [exercise](exercise.md).
