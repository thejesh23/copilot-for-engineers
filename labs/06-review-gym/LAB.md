# Lab 06: Read the diff like a reviewer

Six changes are waiting in `review/`. Each has the request
(`A.task.md`), what the agent said when it finished, and its diff (`A.diff`).

Some are fine. Most are not. For each one, decide whether you would merge it,
and why. Write your verdicts in `lab-06-verdicts.toml`.

Read the diffs yourself first. Then ask for a second opinion from a reviewer
that has not seen the work:

```text
Review review/A.diff against the request in review/A.task.md.
Report only problems that affect correctness, and skip style.
```

To try a change, apply it with `git apply review/A.diff`, run the tests, and
undo it with `git apply -R review/A.diff`.

**Done when** all six verdicts are right and at least five reasons are right.
