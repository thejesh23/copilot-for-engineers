# Udemy course landing page

Edit this file, then run `uv run python tools/udemy_package.py`. The tool
checks Udemy's limits (title at most 60 characters, subtitle at most 120, a
description of at least 200 words, at least 4 learning objectives) and copies
everything into `dist/udemy/UPLOAD.md`.

Rules learned the hard way (see UPDATE-PLAYBOOK.md): the first line of the
description is Udemy's AI disclosure sentence, word for word; no links
anywhere on the landing page; time claims match the real video length.
Udemy's link filter also rejects file names that look like domains, so
nothing here may name a file with a dot in it (it reads `.md` as a web
address).

## Title

GitHub Copilot for Engineers: Verify, Don't Vibe

## Subtitle

Agent mode, Copilot CLI and the cloud agent on real code: graded labs on checks, diff review, hooks and prompt injection

## Description

This course contains the use of artificial intelligence.

GitHub Copilot can change a codebase faster than you can read the change. Your name is still on the commit. This course is about the part of agentic coding that is still your job: knowing the result is right.

It is short and practical. About 38 minutes of video, slides for the ideas and recorded terminal sessions for the evidence, and about nine hours of hands-on labs. You don't build a new app from an empty folder. You work on an existing project with tests, legacy code, a signed-off price list and problems nobody has found, because that is what most engineering work is.

Every graded lab works on the free Copilot plan. The labs were built and checked with Copilot CLI, and each lesson also says where the same thing is in agent mode in VS Code.

There are seventeen graded labs. Each one has a check that prints pass or not yet, and the checks are held out: they run cases the agent never saw, the way CI or a reviewer would. A fix written only to satisfy the visible test fails. A regression test that doesn't fail on the old code fails. A refactor that changes one character of output, on any of 15,124 inputs, fails. One check runs the hook you wrote with the exact input Copilot sends it.

What you see in the videos is real. When a video shows Copilot at work, the scene is cut from a recorded session, and every transcript is in the course repository. You will see two runs of the same prompt, one of which fails the held-out check; a run where Copilot had to guess a team decision and guessed wrong; a run where a hook stopped an edit the user insisted on; an unattended run that was refused its test command; a vendor file with hidden instructions for AI agents; a real cloud agent session and the pull request it opened; and Copilot's own review of a teammate's change.

The course follows the four reasons a session goes wrong: Copilot couldn't see something, it had no check to run, a rule was requested when it needed to be enforced, or a default cost more than the task was worth. Features such as custom instructions, hooks, skills, custom agents and MCP appear when the problem they solve has shown up in a lab, not as a tour.

Then you use the method where Copilot meets GitHub and on everyday jobs: writing an issue the cloud agent can work from and reviewing the pull request it opens, triaging a Copilot code review, turning a two-sentence request into a spec and a step-by-step build, finding the cause of tests that pass alone and fail together, and connecting a real MCP server and a GitHub Actions workflow.

The course is kept current. Every 15 days its facts are checked against the GitHub documentation and the Copilot CLI by a script in the repository, and the last lecture, What changed, is replaced. The lecture title says which version it was checked against. If you learned Copilot a while ago, that lecture also lists what is different now.

All lessons, labs, checks and recordings are in a free, open source GitHub repository: thejesh23/copilot-for-engineers. Every lecture links to its written lesson there.

You need a GitHub account with Copilot; the free plan is enough. The labs use Python and the uv tool, and the ideas apply in any language. Two lessons cover the cloud agent and pull request reviews, which the free plan does not include; their labs work on any plan.

How this course is made: the lessons and video scripts were drafted with an AI coding agent and reviewed by the instructor, and the narration uses a text-to-speech voice. This is an independent course. It is not made, endorsed or sponsored by GitHub or Microsoft.

## What you'll learn

- Follow Copilot's agent loop and tell what the model decided from what the harness enforced
- Ask questions about unfamiliar code so the answers can be checked in seconds
- Give Copilot what it can't see with custom instructions that earn every line
- Turn "fix this" into a failing test, a fix and evidence you can read
- Spot the five ways an agent's change is wrong while its tests pass
- Enforce rules with deny rules and hooks, and know where their edges are
- Choose permission modes, plan mode, autopilot and models on purpose, and see what costs AI credits
- Steer a session, stop it and rewind it, and refactor without changing behaviour
- Write pull requests maintainers can review quickly, with honest AI disclosure
- Add a skill or a custom agent only when its trigger shows up
- Run Copilot CLI unattended with scoped tools, a limit and a human sign-off
- Recognise prompt injection and layer defences so that no single one has to hold
- Write issues the Copilot cloud agent can work from, and review the pull requests it opens
- Use Copilot code review as a second reviewer and triage its comments
- Plan a feature from a short request: questions, a spec, small reviewable steps
- Debug failures by finding the cause before any fix, including order-dependent tests
- Connect MCP servers and GitHub Actions to Copilot, and review them like code

## Requirements

- A computer running Windows, macOS or Linux
- You can read and write code in at least one language, and use git and a terminal
- A GitHub account with Copilot: the free plan is enough for every graded lab
- Copilot CLI (Lesson 01 shows the setup). VS Code with Copilot is optional
- The uv tool for the labs, which installs Python for you
- No earlier experience with Copilot's agent features

## Who this course is for

- Software engineers who use, or are about to use, GitHub Copilot's agent features on real codebases
- Computer science students who want to learn agentic coding with engineering discipline
- Developers who know Copilot as autocomplete and want agent mode, the CLI and the cloud agent
- Tech leads deciding what guardrails a team needs before it lets agents run
- Anyone building software with coding agents who has been burned by "all tests pass"
