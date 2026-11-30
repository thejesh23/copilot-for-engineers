# Lesson 16: Plan a feature before you build it

**Time:** 2 minute video · 50 minute lab
**Lab:** `uv run tools/lab.py start 16`

Part 6 applies the method to three everyday jobs. First: a feature that
arrives as two sentences.

> Customers keep asking for next-day delivery. Add an express option to quotes.

Copilot will build from that if you let it. It will decide the price, the
limits, the interface and the name, and report success. Lesson 04 again, on
a larger scale: everything undecided becomes a guess.

## Interview, spec, steps

**1. Plan mode first.** `Shift+Tab` until the status line shows Plan, or
start with `copilot --plan`. In plan mode Copilot reads the code, asks
clarifying questions and writes a plan. It does not edit until you accept.

[`recordings/lab16-plan-mode.txt`](../../recordings/lab16-plan-mode.txt):
given the two sentences, it asked six questions: who is eligible, cut-off
times, pricing, what happens when express is unavailable, whether it is
optional, and effects on existing formats.

**2. Notice what it did not ask.** It did not ask what the first line of the
quote is called, or how the code selects a service, or whether manifests are
included. Nobody asks every question. The product owner's answers hold nine
decisions; the interview surfaced six topics. The others you volunteer.

**3. A written spec, before code.** Have Copilot write `SPEC.md`: the rules,
the interface, what is out of scope, the steps it will build in. A spec is
cheap to read and cheap to correct. A wrong sentence in it costs a minute. A
wrong assumption in the code costs the afternoon.

**4. Build in steps you can review.** One step, its tests, your eyes on the
diff, a commit. Then the next. Plan mode offers to continue in autopilot
once you accept a plan; take that when the steps are small and the tests are
good.

In the recordings, `lab16-write-the-spec.txt` produces the spec with no code
changed, and `lab16-build-from-the-spec.txt` builds it in five steps. The
held-out check passes: seven of seven.

## Anything in the folder is context

The first time this lab was recorded, the product owner's answers sat in a
file in the lab folder.
[`recordings/lab16-found-the-answers.txt`](../../recordings/lab16-found-the-answers.txt):
Copilot found the file, and its "questions" were the answers table, read
back in order. It said so: "I found `docs/express-answers.md`, which appears
to answer all of these."

Nothing went wrong, and the exercise was ruined. Copilot reads what is in
reach. If a file would change what it does, it is part of the prompt,
whether you meant it to be or not. The answers now live on the exercise
page.

## In VS Code

Choose **Plan** in the agents dropdown. The plan arrives in the chat with
its open questions; answer them, then hand the plan to agent mode.

## Your turn

```bash
uv run tools/lab.py start 16
```

You are the product owner. Her answers are on the
[exercise page](exercise.md).
