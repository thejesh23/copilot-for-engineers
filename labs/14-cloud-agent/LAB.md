# Lab 14: Hand an issue to the cloud agent

The cloud agent works on GitHub, not on your machine. You assign it an issue;
it works in its own environment and comes back with a draft pull request. It
is not in Copilot Free. This lab needs no more than Free: you prepare what the agent
needs, and you review a pull request the cloud agent really opened.

**Part A: the issue is the prompt.** The depot wants `waybill manifest` to
print a currency symbol other than `$`. Write the issue you would assign to
Copilot, in `lab-14-issue.md`: a title on the first line, then the body.
Nobody will be there to answer its questions, so the issue says what is
wanted, what done looks like as a checklist, the command that proves it,
where to look, and what is out of scope.

**Part B: the environment.** The agent starts in a fresh machine. Write
`.github/workflows/copilot-setup-steps.yml` so that machine has uv and
Waybill's dependencies before the agent starts. The job has to be named
`copilot-setup-steps`, and its token should only read.

**Part C: the review.** `review/` holds a real one: the issue the course
assigned to the cloud agent (`cloud-agent-issue.md`), and the pull request it
opened (`cloud-agent-pr.md`, `cloud-agent-pr.diff`). The agent said the tests
pass. Find out. Then answer `lab-14-review.toml`.

To try its change: `git apply review/cloud-agent-pr.diff`, and
`git apply -R review/cloud-agent-pr.diff` to undo it. To try only its test on
today's code: `git apply review/cloud-agent-pr-tests-only.diff`.

**Done when** the check passes. If your plan has the cloud agent, do it for
real afterwards:
the lesson shows how.
