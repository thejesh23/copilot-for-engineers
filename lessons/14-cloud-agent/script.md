# Video script: Hand an issue to the cloud agent

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Hand an issue to the cloud agent
bullets:
- Copilot on GitHub. Not in Copilot Free; the lab works on any plan.

> So far, everything ran on your machine, with you nearby. The cloud agent
> runs on GitHub. You are not there. So your job changes. You write the
> issue before. And you review after.

## Scene 2: How it goes
visual: slide
layout: steps
title: Assign, wait, review
bullets:
- You assign an issue to Copilot
- It works in a fresh machine of its own
- It opens a draft pull request
- A person reviews, and merges

> You assign an issue to {Copilot|Co-pilot}.

> It starts a fresh machine, clones the repository, and works on its own.

> It opens a draft pull request.

> And a person reviews, and merges. The agent cannot approve or merge its
> own work.

## Scene 3: The issue is the prompt
visual: code
file: issue #1
lang: text
focus: 1-2 | 3-7 | 8-9
code:
```
A parcel at the top of a weight band is charged the next band's price
`waybill quote --weight 2000 --to 110001` prints 11.00. The list says 7.00.
## What done looks like
- [ ] A parcel at a band's limit pays that band's price, in every band.
- [ ] A 30 kg parcel is accepted. 30,001 g is still "too heavy".
- [ ] A regression test that fails before the fix and passes after.
- [ ] `uv run pytest -q` passes.
## Out of scope
Do not edit anything under data/tariffs/. The price list is right.
```

> Nobody can answer its questions. So the issue has to. What is wrong, with
> the command that shows it.

> What done looks like, as a checklist. The agent works towards it. And you
> review against it.

> And what is out of scope. Do not edit the price list.

## Scene 4: The session
visual: terminal
file: recordings/cloud-agent-issue.txt
focus: 1 | 2-5 | 6-10
code:
```
● Clone repository thejesh23/waybill-practice …
● Progress update: Plan inclusive tariff boundary fix
    [ ] Add regression tests for every band boundary and zone
    [ ] Fix inclusive weight-band selection
    [ ] Run targeted and full tests and verify CLI behavior …
● Bash: Run focused rate and regression tests
  └ $ uv run pytest -q tests/test_rates_regression.py tests/test_rates.py
    ...........................
    [100%]
    27 passed in 0.03s
```

> The real session. It clones the repository, into its own machine.

> It makes a plan. Tests for every band edge. The fix. Then verify.

> And it works through it. Here, the focused tests. Twenty-seven passed.

## Scene 5: Its report
visual: terminal
file: recordings/cloud-agent-issue.txt
focus: 1-5 | 6-7
notes:
- About ten minutes after the issue was assigned
- A draft pull request: 2 files, +28 -1
code:
```
● Fixed weight-band selection so exact limits use that band’s price. Added
  regression coverage for every band and zone, including the 30 kg limit.
  **Tests:** uv run pytest -q — 66 passed in 0.13s
  CLI checks confirmed that 2,000 g costs 7.00, 30,000 g is accepted, and
  30,001 g is rejected. CodeQL found no alerts. …
# three commits co-authored by Copilot. `gh pr checks` printed:
#   no checks reported on the 'copilot/fix-price-band-charging' branch
```

> Ten minutes later, its report. Fixed. Sixty-six passed. Command line
> checks confirmed. And it ran {CodeQL|code Q L} on its own change, which
> found no alerts.

> Now look at the pull request. No checks reported. The repository's own
> {CI|C I} had not run. By default, workflows wait for a person to approve
> them. So sixty-six passed was the agent's own run. Nothing independent
> had confirmed it yet.

## Scene 6: So check
visual: terminal
focus: 1-3 | 4-6
notes:
- Lab 05's held-out check, run on the agent's branch
- Now someone knows
code:
```
✔ tests/test_rates_regression.py exists
✔ Your regression test fails on the old code
✔ Your regression test passes on your code
✔ The project's own tests pass
✔ The signed-off price list is unchanged
✔ Held-out cases pass (every band edge, both sides of it, other zones, too heavy)
```

> So the course ran its own held-out check, on the agent's branch. The
> regression test fails on the old code. Good.

> The price list is untouched. The held-out cases pass. The change was
> right. And now someone knows it, who is not the author.

## Scene 7: What it cannot do
visual: slide
title: The limits are GitHub's, not the model's
bullets:
- It pushes only to its own branch
- It cannot mark ready, approve or merge
- By default, your workflows wait for a person

> The agent pushes only to its own branch.

> It cannot mark its pull request ready, approve it, or merge it.

> And by default, your workflows wait for a person. Those limits are not
> the model being polite. They are the harness.

## Scene 8: Your turn
visual: slide
title: Your turn: Lab 14
bullets:
- Write the issue
- Write the setup steps
- Review the agent's real pull request

> Your turn. The lab works on any plan. Write an issue the agent could work
> from.

> Write the setup steps for its machine.

> And review the real pull request from this lesson. Then, a second
> reviewer.
