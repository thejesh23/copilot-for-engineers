# Lesson 10: From a change to a pull request

**Time:** 1 minute video · 20 minute lab
**Lab:** `uv run tools/lab.py start 10`

A pull request is where your change meets another person. Copilot can
produce the branch, the commits and the description in a minute. The
reviewer still spends their own minutes on it, and your name is on it.

## What a reviewer wants

Four things, briefly:

1. **What was wrong**, in the user's terms. "A 2 kg parcel was quoted the
   5 kg price", not "fixed comparison operator".
2. **What you changed, and why that fixes it.**
3. **How you tested it**: the command, in backticks, so they can run it.
4. **Which issue it closes**, and how AI was used if the project asks.

Forty to a hundred and eighty words. A reviewer reads dozens of these.

## The words are yours

Copilot will draft the description. Read the draft against the diff:

- **Every claim is one you checked.** "All tests pass": you ran them, and
  you say how many. "No behaviour change": you can say how you know.
- **Cut the filler.** "This PR aims to", "comprehensive", "robust",
  "seamless", "enhance": none of it tells a reviewer anything.
- **Cut what the diff already shows.** A list of every file touched is the
  diff, slower.

## Say how AI was used

Many projects now ask. Some refuse AI-assisted changes entirely; read
`CONTRIBUTING.md` before you open the pull request. One honest line is
enough: what the tool did, and what you checked yourself.

Copilot also signs its own work. When it commits, it adds a trailer, unless
the `includeCoAuthoredBy` setting has been turned off:

```text
Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>
```

You can see it in
[`recordings/lab09-refactor.txt`](../../recordings/lab09-refactor.txt). The
history already says an agent was involved. Your description should not say
less than your commits do.

## The mechanics

```bash
git switch -c fix-band-edges
```

```bash
git push -u origin fix-band-edges
```

```bash
gh pr create --title "Charge a parcel at the top of a band that band's price" --body-file pr.md
```

In a Copilot CLI session, `/pr` works with the pull request of the current
branch, and "create a pull request for this branch" does all three steps: it
will ask before it pushes. Pushing is the moment the work leaves your
machine. Read the diff before it, not after.

## In VS Code

The Source Control view commits and pushes; the GitHub Pull Requests
extension creates the pull request. Copilot can draft the title and
description there too. The same reading applies.

## Your turn

```bash
uv run tools/lab.py start 10
```

Then do the [exercise](exercise.md).
