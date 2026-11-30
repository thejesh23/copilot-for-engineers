# Lesson 19: Capstone: a real change in a repository you care about

**Time:** 2 minute video · your own time
**Lab:** a checklist. You are the check.

Seventeen labs had a check that said PASS. Your own repository does not come
with one. The capstone is one real change, in code you care about, where you
supply what the labs supplied.

## Pick the change

Small and real: a bug with a reproduction, a missing test, a refactor of one
ugly function, a small feature someone asked for. Something you would be
content to have reviewed by a colleague.

Not for this: anything security-critical, anything you could not check
yourself, a repository whose `CONTRIBUTING.md` refuses AI-assisted changes.

## The checklist

**Before**

- [ ] I can say what done looks like, as things I can run.
- [ ] The repository has an instructions file with the test command and the
      decisions that are not in the code. If not, I wrote one first, short.
- [ ] I know which rules have no exceptions here, and whether anything
      enforces them.

**During**

- [ ] For a bug: a failing test first, and I saw it fail.
- [ ] For a refactor: the behaviour pinned first, and committed.
- [ ] For a feature: questions, then a written plan, then steps.
- [ ] I gave Copilot only the tools the job needed.
- [ ] I committed when the tests were green, and went back when they were
      not.

**After**

- [ ] I read the diff: the tests first, the file list, the error handling.
- [ ] No existing test was loosened or removed without a reason I agree with.
- [ ] No file changed that the task did not need.
- [ ] I ran the check myself, and I can paste the command and its output.
- [ ] I tried at least one input that was not in any test.
- [ ] A second reviewer that did not write it read the change (`/review`, or
      a person).
- [ ] The pull request says what was wrong, what changed, how it was tested,
      and how AI was used.

Thirteen boxes of the fifteen is a pass. The two you skipped are worth a
sentence in the pull request.

## What you built on the way

By now your own repository can have what Waybill has: an instructions file
that earns its lines, a hook for the rule that must hold, a reviewer agent,
a skill for the procedure you kept explaining. Add each when its trigger
shows up, and not before.

## In VS Code

The checklist is the same. Only the buttons differ.

## Your turn

The [exercise](exercise.md) is the checklist, to copy into your pull request.
