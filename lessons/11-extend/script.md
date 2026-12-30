# Video script: Skills and custom agents

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Skills and custom agents
bullets:
- When each earns its place.

> {Copilot|Co-pilot} can be extended in half a dozen ways. Most courses tour
> them. That gets the order wrong. Add one when its trigger shows up.

## Scene 2: Triggers
visual: slide
layout: cards
title: Add one when its trigger shows up
bullets:
- It keeps not knowing a fact | An instruction
- You explained a procedure twice | A skill
- You want a specialist with fewer tools | A custom agent
- A rule must hold | A hook

> It keeps not knowing a fact about the project. That is an instruction.
> Lesson four.

> You explained the same procedure a second time. That is a skill.

> You want a specialist, with fewer tools. That is a custom agent.

> And a rule that must hold is a hook. Lesson seven. Today, the middle two.

## Scene 3: A skill
visual: code
file: .github/skills/release-notes/SKILL.md
lang: text
focus: 1-4 | 6-8
code:
```
---
name: release-notes
description: Draft Waybill release notes from the commits since the last
  tag. Use when asked for release notes or a changelog entry.
---
1. Find the last release: `git describe --tags --abbrev=0`.
2. List what changed since: `git log --oneline LAST_TAG..HEAD`.
3. Group the changes under three headings: Fixed, Changed, Added.
```

> A skill is a folder, with one file. At the top, a name, and a
> description. The description does the work. It is the only part
> {Copilot|Co-pilot} reads, until a task matches.

> Then the procedure. Which command finds the last release. Which lists the
> changes. How to group them. It costs nothing on the days you don't need
> it.

## Scene 4: The skill, used
visual: terminal
file: recordings/lab11-skill.txt
focus: 1 | 2-3 | 4-7
code:
```
> Draft the release notes for the next release. …
● skill(skill=release-notes)
  └ Skill "release-notes" loaded successfully. Follow the instructions in the skill …
● bash(git describe --tags --abbrev=0)
  └ v0.4.0 …
● bash(git --no-pager log --oneline v0.4.0..HEAD)
  └ b5425c8 Add the release-notes skill, the reviewer agent and the changes to review
```

> A real run. Draft the release notes for the next release. Nothing about
> how.

> The first tool call. Skill, release notes. Loaded.

> And then the commands from the skill, in its order. Git describe, for the
> last tag. Git log, from that tag. Nobody had to explain it a third time.

## Scene 5: A custom agent
visual: code
file: .github/agents/reviewer.agent.md
lang: text
focus: 1-3 | 4 | 6-8
code:
```
---
name: reviewer
description: Reviews a change against its request. Read-only.
tools: ["read", "search"]
---
You review a change you did not write.
You cannot edit files or run commands.
Do not fix anything. The author decides what to do.
```

> A custom agent is a specialist. A name, and a description.

> And this line is the point. Tools. Read, and search. Leave it out, and the
> agent has every tool.

> Then its instructions. A reviewer that can edit will helpfully fix what it
> finds. Then you have two changes nobody reviewed. Fewer tools is the
> feature.

## Scene 6: The agent, used
visual: terminal
file: recordings/lab11-reviewer.txt
focus: 1-2 | 3-4
code:
```
# Command: copilot -p "…" --model=auto --agent=reviewer …
> Review review/C.diff against the request in review/C.task.md. …
● **Finding:** `tests/test_quote.py:22` weakens the insurance test instead of verifying
  the new minimum.
```

> Start it by name. {--agent reviewer|Dash dash agent, reviewer}. And give it a change to
> review.

> It reads, it searches, and it reports. A file. A line. A reason. It
> changed nothing. It could not.

## Scene 7: Your turn
visual: slide
title: Your turn: Lab 11
bullets:
- One skill: release notes
- One agent: a read-only reviewer
- Then point the reviewer at Lab 06

> Your turn. One skill, for release notes.

> One agent. A reviewer that can only read.

> Then point your reviewer at the changes from lab six, and see what it
> finds. Next, letting it run without you.
