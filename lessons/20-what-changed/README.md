# Lesson 20: What changed: checked against Copilot CLI 1.0.129

**Time:** 2 minute video · 5 minutes to check your version
**Lab:** none. This lesson is replaced every 15 days.

**Checked on 2026-12-30** against Copilot CLI **1.0.129** and the GitHub
Copilot documentation of that day. **Next check: 2027-01-14.**

Copilot changes weekly. This lesson is how the course stays honest about
that: every claim that a release could make false is listed in
[`course-facts.toml`](../../course-facts.toml) with its source, a script
checks all of them, and this page says what moved.

## This edition

It is the second. 53 facts were checked: 27 against the CLI's own help, 26
against the documentation. All matched.

### What the course got wrong, and fixed

Before this edition the course was reviewed by three independent AI
reviewers that had not seen it being made: one walked every lab from a new
clone, one compared every frame of every video with its narration, one
checked each statement against the CLI's help and the documentation. They
found mistakes. The ones that changed what a lesson says:

- **A hook with only `bash` does run on Windows**, in bash. Lesson 07 said
  it did nothing there.
- **MCP servers are set up separately in each place.** The cloud agent and
  Copilot code review take theirs from the repository's settings on GitHub,
  not from a file. Lessons 01 and 18 said otherwise.
- **Copilot Student has the cloud agent and pull request reviews.** The
  course said "paid plans".
- **The hook from Lab 07 stops the reads it recognises, not every read.**
  `cat .env` is denied; `cat .en?` is not. Lesson 13 now says so.
- **Each recording's header gave the number of requests as its cost.** The
  real costs were in the raw files: the 24 recorded lab runs cost 8.39 AI
  credits in total, between 0.06 and 0.95 each.
- Sixteen exercises showed a check command that only works from the
  repository root, after sending you into `practice/waybill`.

### What a new run taught the course

The same one-sentence question was run twice
([`recordings/lab08-the-bill.txt`](../../recordings/lab08-the-bill.txt)): on
a named light model it cost 0.16 AI credits, and with the model left to the
automatic choice it cost 7.64. The model decides most of what a session
costs. On Copilot Free the model is chosen for you, so look at `/usage`.

### What changed in Copilot CLI, 1.0.118 to 1.0.129

Mostly fixes. Three things a learner of this course may notice:

- `/add-dir DIR --save` keeps access to a folder for later sessions in the
  same repository; `/list-dirs` shows saved folders and `/remove-dir` takes
  one away (1.0.129).
- Assisted permissions no longer approves on its own an action that an
  organization's `permissions.ask` rule covers: a person is asked (1.0.119).
- Hooks from installed plugins run in a folder you have not trusted.
  Repository hooks, the kind Lesson 07 teaches, still need a trusted folder
  (1.0.119).

## If you learned Copilot a while ago

| Then | Now |
|---|---|
| "Premium requests", with a multiplier per model | **AI credits**, since 1 June 2026: tokens in and out, priced by model. `/usage` shows a session's cost |
| The "coding agent" | The **cloud agent**. Same idea: assign an issue, get a draft pull request |
| Copilot in the terminal suggested a command | **Copilot CLI** (`copilot`) is a full agent: it reads, edits, runs, and has plan mode, hooks, skills and custom agents |
| Copilot CLI needed a paid plan | It is in **every plan**, Copilot Free included |
| Instructions lived in one file | `.github/copilot-instructions.md`, path-specific `*.instructions.md`, and `AGENTS.md` are all read, and combined |
| "Be careful" in the instructions | Hooks (`.github/hooks/`) enforce; instructions only ask |

## Check your own version

```bash
copilot --version
```

```bash
copilot update
```

Inside a session, `/changelog` lists what each version changed, and
`/changelog summarize` gives you the short form. When a lesson and your
screen disagree, your screen is right.

For maintainers, the whole check is one command:

```bash
uv run tools/freshness.py
```

## Earlier editions

- **2026-11-30, Copilot CLI 1.0.117.** The first edition: 42 facts, all
  matched. Recording real runs corrected the course three times while it was
  being made: `--max-ai-credits` accepts 30 at the least; a model picked by
  automatic selection failed on Copilot's side for some prompts that day,
  and those runs were repeated with a named model; and Copilot reads what is
  in reach, including files a lab did not mean as context (Labs 16 and 18
  were rearranged because of it).

## Found something out of date?

Open an issue on the course repository with the lesson number and what your
screen shows. The next 15-day check will pick it up.
