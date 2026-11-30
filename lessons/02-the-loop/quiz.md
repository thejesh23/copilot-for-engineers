# Quiz 02

**1. What are the three phases of the loop?**

<details><summary>Answer</summary>

Gather context, take action, verify results. They repeat and blend together.
</details>

**2. A recording shows a command refused with "Permission denied". Was that
the model or the harness?**

<details><summary>Answer</summary>

The harness: Copilot's permission check, following the flags the run was
started with. What to try next was the model's decision.
</details>

**3. Two runs of the same prompt both report that all tests pass. One fails
the lab check. How?**

<details><summary>Answer</summary>

The check runs held-out cases: other ways of writing a weight, and bad input
that must still be rejected. A fix written for the one example in the visible
test passes that test and fails those.
</details>

**4. What should you read before you believe "done"?**

<details><summary>Answer</summary>

The diff, and the evidence: the command that was run and its output.
</details>
