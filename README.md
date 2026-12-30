# GitHub Copilot for Engineers: Verify, Don't Vibe

A short, practical course on agentic coding with GitHub Copilot, for software
engineers and computer science students. Twenty lessons and seventeen
graded labs, built and checked with Copilot CLI, with notes for VS Code in
every lesson.

Copilot can change a codebase faster than you can read the change. This
course is about the part that is still your job: knowing the result is right.

**Last checked against Copilot CLI 1.0.129 on 2026-12-30.** The next check is
due 2027-01-14 ([how](publishing/UPDATE-PLAYBOOK.md)).

## Start

```bash
git clone https://github.com/thejesh23/copilot-for-engineers
cd copilot-for-engineers
uv run pytest -q practice        # 42 passed
uv run tools/lab.py status
```

Then [Lesson 01](lessons/01-verify-dont-vibe/). The full list is in
[CURRICULUM.md](CURRICULUM.md). When something doesn't behave as a lesson
shows, see [TROUBLESHOOTING.md](TROUBLESHOOTING.md).

You need git, [uv](https://docs.astral.sh/uv/), and GitHub Copilot: Copilot
CLI, or VS Code with Copilot, or both. **Copilot Free is enough for every
graded lab.** The cloud agent and pull request reviews (Lessons 14 and 15)
are not in Copilot Free, so trying them for real takes Copilot Student or a
paid plan; their labs do not. The labs were built and checked with Copilot
CLI. It works on Windows (PowerShell), macOS and Linux, and CI runs every lab
check on Windows and Linux. The practice project is Python; the ideas are
not.

## How the labs work

```bash
uv run tools/lab.py start 05     # new branch, lab files added and committed, brief at practice/waybill/LAB.md
cd practice/waybill && copilot   # do the work with Copilot (or open this folder in VS Code)
uv run tools/lab.py check 05     # from the repository root: pass, or what to look at
```

- The practice project is [Waybill](practice/waybill/), a small
  shipping-quote calculator with tests, a legacy corner, a signed-off price
  list and a few problems nobody has found.
- The checks live in [`labs/held-out/`](labs/held-out/), outside the
  directory Copilot works in. They run cases the agent never saw, the way CI
  or a reviewer would. Reading them first only cheats you.
- Every check is proved in CI: it fails on the starting state and passes on a
  reference solution.

## What is in the videos

Terminal scenes are cut from [`recordings/`](recordings/): real Copilot runs
on the labs, shortened and never reworded. Among them: two runs of one
prompt, one of which fails the held-out check; a run where Copilot had to
guess a team decision and guessed wrong; one where a hook stopped an edit the
user insisted on; an unattended run that was refused its test command; a
vendor file with hidden instructions; a real cloud agent session and the pull
request it opened; and Copilot's own review of a teammate's change.

## How this course is made

This course contains the use of artificial intelligence. The lessons and
video scripts were drafted with an AI coding agent and reviewed by the
instructor. The narration is a text-to-speech voice. Every lab check is
tested, and every version-sensitive claim is listed in
[`course-facts.toml`](course-facts.toml) with the source it came from.

This is an independent course. It is not made, endorsed or sponsored by
GitHub or Microsoft. "GitHub" and "GitHub Copilot" are trademarks of their
owners.

## For maintainers

```bash
uv run pytest                               # labs, lessons, tools
uv run python tools/check_lessons.py        # every lesson has its four files and a valid script
uv run tools/freshness.py                   # facts against the documentation and the installed CLI
uv run tools/record_session.py NAME --cwd DIR "prompt" -- FLAGS   # record a real run
uv run python tools/quote_recording.py lessons/NN-name/script.md   # fill a script's scenes from recordings
uv run python tools/render_video.py lessons/02-the-loop            # render one lecture
uv run python tools/udemy_package.py        # build dist/udemy/
```

MIT licensed.
