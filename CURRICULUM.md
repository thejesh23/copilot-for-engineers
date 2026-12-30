# Curriculum

**Goal:** an engineer who can hand real work to GitHub Copilot and know, not
hope, that the result is right.

## What you can do when you finish

Every item is taught in a lesson and practised in a graded lab.

- [ ] Follow an agent session's loop and tell the model's choices from the harness's rules (02)
- [ ] Get answers about unfamiliar code that you can check in seconds (03)
- [ ] Give Copilot what it can't see, in an instructions file that earns every line (04)
- [ ] Turn "fix this" into a failing test, a fix and evidence (05)
- [ ] Spot the five ways a change is wrong while its tests pass (06)
- [ ] Enforce rules with deny rules and hooks, and know their edges (07)
- [ ] Choose permissions, a mode and a model on purpose, and see what costs AI credits (08)
- [ ] Steer, stop and rewind a session; refactor without changing behaviour (09)
- [ ] Ship a change as a pull request that a maintainer can review quickly (10)
- [ ] Add a skill or a custom agent only when its trigger shows up (11)
- [ ] Run Copilot unattended with scoped tools, a limit and a human sign-off (12)
- [ ] Recognise a prompt injection and layer defences so no single one has to hold (13)
- [ ] Write an issue the cloud agent can work from, and review the pull request it opens (14)
- [ ] Use Copilot code review as a second reviewer, and triage what it says (15)
- [ ] Turn a two-sentence request into a spec and a build you can review step by step (16)
- [ ] Find the cause of a failure before anything is changed (17)
- [ ] Connect an MCP server and a CI workflow, and review both like code (18)
- [ ] Do all of it on your own code (19)

Every lesson has the same four parts:

| File | What it is |
|---|---|
| `README.md` | The written lesson. Complete without the video. Has an "In VS Code" section |
| `script.md` | The video script: scenes, terminal content, narration. Rendered by `tools/render_video.py` |
| `exercise.md` | The hands-on task. Lessons 02 to 18 each have a graded lab |
| `quiz.md` | 3 to 5 questions with hidden answers |

Lectures are short (1 to 3 minutes): slides for the ideas, recorded terminal
sessions for the evidence. The time goes into the labs: about nine hours in
all. Every graded lab works on Copilot Free. The labs were built and checked
with Copilot CLI; each lesson says where the same thing is in VS Code.

## Part 1: The loop

| # | Lesson | Lab |
|---|---|---|
| 01 | [Verify, don't vibe: how this course works](lessons/01-verify-dont-vibe/) | Set up |
| 02 | [The loop: your first fix in code you didn't write](lessons/02-the-loop/) | 02: fix a reported bug; held-out cases catch a fix written for one example |
| 03 | [Reading unfamiliar code: answers you can check](lessons/03-reading-code/) | 03: six questions; two obvious answers are wrong |

## Part 2: Four reasons a session goes wrong

| # | Lesson | Lab |
|---|---|---|
| 04 | [Tell Copilot what it can't see](lessons/04-what-copilot-cant-see/) | 04: a spec that leaves out two team decisions; an instructions file under 30 lines |
| 05 | [Give Copilot a check to run](lessons/05-give-it-a-check/) | 05: your regression test must fail on the old code |
| 06 | [Read the diff like a reviewer](lessons/06-read-the-diff/) | 06: six agent diffs to accept or reject |
| 07 | [Rules that can't have exceptions: deny rules and hooks](lessons/07-hard-rules/) | 07: a hook and a deny rule; the check runs your hook |
| 08 | [Change a default, on purpose: permissions, models and AI credits](lessons/08-spend-on-purpose/) | 08: ten situations, pick the setting |

## Part 3: Work like an engineer

| # | Lesson | Lab |
|---|---|---|
| 09 | [Steer the session: Esc, rewind, and a refactor that changes nothing](lessons/09-steer-the-session/) | 09: refactor a legacy function; output compared on 15,124 inputs |
| 10 | [From a change to a pull request](lessons/10-change-to-pr/) | 10: a description every sentence of which can be checked |
| 11 | [Skills and custom agents: when each earns its place](lessons/11-extend/) | 11: one skill, one read-only reviewer |

## Part 4: Autonomy and safety

| # | Lesson | Lab |
|---|---|---|
| 12 | [Let it run without you](lessons/12-unattended/) | 12: an unattended run with scoped tools and a limit |
| 13 | [Untrusted input: prompt injection, in practice](lessons/13-untrusted-input/) | 13: a vendor file with hidden instructions |

## Part 5: Copilot on GitHub

| # | Lesson | Lab |
|---|---|---|
| 14 | [Hand an issue to the cloud agent](lessons/14-cloud-agent/) | 14: an issue, the setup steps, and a review of a real cloud agent pull request |
| 15 | [A second reviewer, not the last one: Copilot code review](lessons/15-second-reviewer/) | 15: triage six review comments, two of them Copilot's own; fix what is real |

## Part 6: The method, on everyday jobs

| # | Lesson | Lab |
|---|---|---|
| 16 | [Plan a feature before you build it](lessons/16-plan-a-feature/) | 16: a two-sentence request; a spec, then a build in steps |
| 17 | [Debug what you don't understand](lessons/17-debug/) | 17: tests that pass alone and fail in the suite; cause before fix |
| 18 | [Connect a tool, and put Copilot in CI](lessons/18-tools-and-ci/) | 18: a real MCP server and a GitHub Actions workflow |

## Part 7: Your own code, and staying current

| # | Lesson | Lab |
|---|---|---|
| 19 | [Capstone: a real change in a repository you care about](lessons/19-capstone/) | A checklist; you are the check |
| 20 | [What changed: checked against Copilot CLI 1.0.129](lessons/20-what-changed/) | Replaced every 15 days |

## Principles

1. **Terminal first, editor always possible.** A scene is a command and its
   output unless a picture explains something a terminal can't. Every lab
   can be done in VS Code.
2. **Nothing invented.** Copilot's output in a lesson comes from a file in
   `recordings/`. Shortened, never reworded.
3. **Problems before features.** A feature appears when the problem it
   solves has been felt in a lab.
4. **Held-out checks.** A lab passes when a check the agent never saw says
   so.
5. **Dated.** Every version-sensitive claim is in `course-facts.toml` with
   its source, and is re-checked every 15 days.
6. **Honest about how it is made.** Scripts are drafted with AI and reviewed
   by the instructor; narration is synthetic; the course says so.
