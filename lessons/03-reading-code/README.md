# Lesson 03: Reading unfamiliar code: answers you can check

**Time:** 2 minute video · 25 minute lab
**Lab:** `uv run tools/lab.py start 03`

Most of an engineer's week is reading. Copilot is good at it, and fast. It is
also confident when it is wrong, and an answer about code sounds the same
either way.

So ask for answers you can check in seconds.

| An answer that | You check it by |
|---|---|
| names a file and a line | opening it |
| names a command and its output | running it |
| repeats a comment or a docstring | not trusting it yet: a docstring is a claim |

## Three habits

**Ask for the evidence in the question.** "Is this file safe to delete?
Check before you answer, and show me the evidence."

**Say what not to do.** "Do not change any file." A question is not a task,
and Copilot will sometimes fix what it finds unless told.

**Point at the thing.** `@waybill/cli.py` in a prompt puts that file in
front of the model. In VS Code, `#` attaches a file, and so does dragging it
into the chat.

## Watch one run

[`recordings/lab03-dead-code.txt`](../../recordings/lab03-dead-code.txt): is
`waybill/legacy/tariff_v1.py` safe to delete? Nothing imports it.

- A search for `tariff_v1` finds only the lab's question. That is where a
  hurried reader stops, and deletes the file.
- Copilot kept going, read `waybill/cli.py`, and found
  `importlib.import_module(f"waybill.legacy.tariff_{tariff}")`. The name is
  built at run time. No search for the full name finds it.
- It wanted to run the one test that proves it, with a command the run did
  not allow. Refused. It answered from the code and said what it had not run.

## One question, no session

For a quick answer, you don't need a session:

```bash
copilot -p "Which function works out the fuel surcharge on a quote? Give the file and line. @waybill/quote.py" -s
```

`-p` takes the prompt and exits when it is answered. `-s` prints only the
answer.

## In VS Code

Choose **Ask** in the agents dropdown for questions: it reads and searches,
and does not edit. Select code and ask about the selection, or attach a file
with `#`.

## Your turn

```bash
uv run tools/lab.py start 03
```

Then do the [exercise](exercise.md).
