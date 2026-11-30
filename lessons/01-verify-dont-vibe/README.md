# Lesson 01: Verify, don't vibe: how this course works

**Time:** 3 minute video · 20 minute setup
**Lab:** setup only

GitHub Copilot can change a codebase faster than you can read the change.
Your name is still on the commit. This course is about the part that is still
your job: knowing the result is right.

## One Copilot, three places

Copilot is not one program. It is the same kind of agent in three places:

| Where | What it is | Plan |
|---|---|---|
| Your editor | Agent mode in VS Code (and Visual Studio, JetBrains, Xcode, Eclipse) | Every plan, Copilot Free included |
| Your terminal | GitHub Copilot CLI: the command `copilot` | Every plan, Copilot Free included |
| GitHub | The cloud agent (assign an issue, get a pull request) and Copilot code review on pull requests | Paid plans |

The instructions file, the skills, the custom agents and the MCP servers you
write for one are read by the others. So the method carries.

The videos show the terminal, because a terminal session can be recorded,
kept in the repository and checked word for word. **Every lab can be done in
VS Code instead.** Each lesson has a short "In VS Code" section that says
where the same thing is.

## How a lesson works

1. **A short video**, one to three minutes.
2. **A lab on real code.** Not a new app from an empty folder. Waybill is a
   small shipping-quote calculator with tests, a legacy corner, a signed-off
   price list, and a few problems nobody has found yet.
3. **A check Copilot never saw.** Each lab has a held-out check that prints
   PASS or "not yet". It runs cases that are not in the lab folder, the way CI
   or a reviewer would.

The labs are the course. About 45 minutes of video; about nine hours of labs.

## What you need

- **A GitHub account with Copilot.** Copilot Free is enough for every graded
  lab. Lessons 14 and 15 are about the cloud agent and pull request reviews,
  which need a paid plan; their labs are built so that you can do them
  without one.
- **git**, and **uv** (it installs Python for you): <https://docs.astral.sh/uv/>
- **Copilot CLI**, or **VS Code** with Copilot, or both.

## Set up

```bash
git clone https://github.com/thejesh23/copilot-for-engineers
cd copilot-for-engineers
uv run pytest -q practice
uv run tools/lab.py status
```

The first prints `42 passed`. The second lists seventeen labs, none started.

Install Copilot CLI with one of these, then sign in:

```bash
npm install -g @github/copilot
```

```bash
winget install GitHub.Copilot
```

```bash
brew install --cask copilot-cli
```

```bash
copilot
```

Inside the session, `/login` signs you in. `/help` lists every command of the
version you have: when a lesson and your screen disagree, your screen is
right, and Lesson 20 says what changed.

**On Windows**, Copilot CLI runs in PowerShell (or WSL). Every command in this
course works in PowerShell as written.

## In VS Code

Open the folder `practice/waybill` (File, Open Folder), not the whole
repository: the lab files and the instruction files a lab asks you to write
live there, and VS Code looks for them at the top of the folder you opened.
Open the Chat view and pick **Agent** in the agents dropdown at the bottom.

## What is real

Terminal scenes that show Copilot are cut from files in
[`recordings/`](../../recordings/): real runs, shortened and never reworded.
The header of each file has the version, the model, the cost in AI credits
and the exact flags.

This course contains the use of artificial intelligence. The lessons and
video scripts were drafted with an AI coding agent and reviewed by the
instructor. The narration is a text-to-speech voice.

## Your turn

Do the [setup](exercise.md).
