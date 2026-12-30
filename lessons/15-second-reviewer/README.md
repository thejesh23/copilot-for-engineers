# Lesson 15: A second reviewer, not the last one: Copilot code review

**Time:** 2 minute video · 35 minute lab
**Lab:** `uv run tools/lab.py start 15`
**Plan:** review on pull requests is not in Copilot Free; Copilot Student and the paid plans have it. `/review` in the CLI and "review selection" in VS Code are in every plan.

Copilot can review a change in under a minute. It reads every line, it does
not get tired at file thirty, and it knows nothing about your project except
what is written down. All three matter.

## Three places to ask

| Where | How | Plan |
|---|---|---|
| Copilot CLI | `/review` in a session: a review agent reads your changes. `/security-review` looks for vulnerabilities | Every plan |
| VS Code | Select code, right-click, **Review**. Or Source Control, **Code Review - Uncommitted Changes** | Selection: every plan. Uncommitted changes: not Copilot Free |
| A pull request on GitHub | Request a review from **Copilot** under Reviewers, or `gh pr edit 2 --add-reviewer "@copilot"` | Not Copilot Free |

Review before the pull request, not only on it: `/review` on your own change
costs a teammate nothing.

## A real review

The course opened a pull request with a teammate-style change: the volume
discount from Lab 04, with three things wrong. The tests passed.
[`recordings/pr-review-volume-discount.txt`](../../recordings/pr-review-volume-discount.txt)
is what Copilot wrote: "Changes recommended", and two comments.

- Line 8: ten parcels get no discount, though the spec says ten or more.
- Line 12: the 5% is taken from totals, which include surcharges, **"although
  only base prices are eligible"**; and rounding each parcel separately gives
  242 cents where 248 is right.

Where did "only base prices are eligible" come from? Not from the code. From
`.github/copilot-instructions.md`, the file from Lesson 04. **A reviewer who
does not know the rules can only check the code against itself.** Written
down, the team's decisions become review criteria.

[`recordings/lab15-local-review.txt`](../../recordings/lab15-local-review.txt)
is `/review` on the same change in a terminal, on any plan: the same three
problems.

## What it did not say

Neither review asked why the tests had let this through: nothing tests a
manifest of exactly ten parcels, the number the spec names. A person noticed
that. A reviewer comments on what is in the diff more readily than on what is
missing from it.

## Triage: right, fussy, or wrong

Every review comment, from a person or a model, is one of three things:

- **Must fix.** A real problem. Fix it before merging.
- **A nit.** True and harmless. Take it or leave it.
- **Mistaken.** Wrong about the code or the spec. Say why, and move on.

**Check a reviewer's numbers before you repeat them.** Copilot's comment
says eleven 4.50 bases give 242 instead of 248. Run it:

```bash
uv run python -c "print(11*round(450*0.05), (4950*500+5000)//10000)"
```

`242 248`. It was right. Now you know, and can say so in the thread.

## Not the last reviewer

On a pull request, Copilot leaves a **Comment** review. It does not approve,
it does not block, and it does not count towards required approvals unless
your organization configures that. A person still decides. That is the
right arrangement: it is one more reader who has read everything, not the
owner of the outcome.

## In VS Code

Review comments appear inline and in the Comments panel, with a suggested
change you can apply or discard. Applied suggestions are not committed for
you.

## Your turn

```bash
uv run tools/lab.py start 15
```

Then do the [exercise](exercise.md).
