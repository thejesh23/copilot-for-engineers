# Lesson 14: Hand an issue to the cloud agent

**Time:** 2 minute video · 40 minute lab
**Lab:** `uv run tools/lab.py start 14`
**Plan:** the cloud agent is not in Copilot Free; Copilot Student and the paid plans have it. The lab needs no plan above Free.

Everything so far ran on your machine, with you nearby. The cloud agent runs
on GitHub. You assign it an issue; it starts a fresh machine, clones the
repository, works on its own, and opens a draft pull request. You find out
when it asks for your review.

That changes what your job is. You are not steering. You write the issue
before, and you review after.

## Three things you prepare

**1. The issue is the prompt.** Nobody can answer its questions, so the
issue has to. A good one has:

- what is wrong or wanted, in a few sentences;
- **what done looks like**, as a checklist;
- the command that proves it;
- where to look;
- what is out of scope.

Good tasks for the agent are well-scoped: a bug with a reproduction, a small
feature, tests for existing code, a documentation fix. Keep the ambiguous,
the security-critical and the "redesign this" for yourself.

**2. The environment.** The agent's machine is new every time.
`.github/workflows/copilot-setup-steps.yml` prepares it: a single job named
exactly `copilot-setup-steps`, on the default branch, that checks out the
code and installs what the tests need. Give that job `contents: read`;
Copilot gets its own token.

**3. The rules.** The agent reads the same `.github/copilot-instructions.md`
(Lesson 04), runs the hooks in `.github/hooks/` (Lesson 07, their `bash`
commands, on Linux), and can use the repository's skills and custom agents.
What you wrote for your terminal already applies.

## Start it

Any of these, on a plan that has the cloud agent:

```bash
gh issue edit 1 --add-assignee "@copilot"
```

```bash
gh agent-task create "Fix issue #1"
```

or `/delegate` inside a Copilot CLI session, or the Agents panel on
GitHub. Follow it with `gh agent-task list` and
`gh agent-task view SESSION --log`.

## A real session

[`recordings/cloud-agent-issue.txt`](../../recordings/cloud-agent-issue.txt)
is the course's own run: the band-edge bug from Lab 05, written as an issue
and assigned to Copilot. In about ten minutes it explored with a subagent,
made a plan, wrote the regression tests, saw them fail, fixed one line, ran
the suite, ran CodeQL on its own change, and opened a
draft pull request: two files, 28 lines added, one removed.

Then the lesson of the session:

```text
$ gh pr checks 3
no checks reported on the 'copilot/fix-price-band-charging' branch
```

The repository's CI had not run. By default, workflows do not run on the
agent's pull request until a person with write access approves them. "66 passed" was the
agent's own run, in its own machine. Nothing independent had confirmed it.

So the course ran Lab 05's held-out check against the agent's branch. It
passed, six of six. The change was right. Now someone knew.

## What the agent cannot do

- Push to more than one branch: a new `copilot/…` branch, or the pull
  request's own branch when you mention it on an existing pull request.
- Mark its pull request ready, approve it, or merge it.
- Run your workflows without a person's approval (by default).
- Count your approval of its work, if you are the one who asked for it:
  another reviewer has to approve.

These limits are GitHub's, not the model's. They are the harness again.

## Send it back

Review the pull request like any other. To ask for changes, mention
`@copilot` in a comment; batch several comments in one review so it sees
them together. Or push to the branch yourself.

## In VS Code and the CLI

You can hand a task to the cloud agent from VS Code's chat, and from a CLI
session with `/delegate`. The session keeps running on GitHub when you close
the laptop.

## Your turn

```bash
uv run tools/lab.py start 14
```

Then do the [exercise](exercise.md).
