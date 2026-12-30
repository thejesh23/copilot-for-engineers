# Video script: Steer the session, and a refactor that changes nothing

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Steer the session
bullets:
- And a refactor that changes nothing.

> A session is not a question and an answer. It is something you steer,
> while it moves. First the controls. Then a job that needs them.

## Scene 2: The controls
visual: slide
layout: cards
title: The controls
bullets:
- Steer | Type while it works. It folds your words into the task.
- Stop | Esc twice. Or Control C, once.
- Go back | Esc twice when idle, or /rewind. The files too, if you choose.
- Keep | A commit, when the tests are green.

> You can type while it works. Your words are folded into the task. That is
> steering.

> Escape, twice, stops it.

> Escape twice when it is idle opens rewind. Pick an earlier prompt, and
> restore the conversation, or the conversation and the files. Rewind cannot
> be undone.

> And the undo that lasts is git. A commit, when the tests are green.

## Scene 3: The job
visual: slide
title: One function. Seventy lines. It works.
bullets:
- It prints the summary taped to every pallet
- Make it readable
- Change nothing it prints. Not one character.

> The job. One function, seventy lines, a branch for every option. It prints
> the summary the depot tapes to every pallet. It works.

> Make it readable.

> And change nothing it prints. Not one character, for any option. A
> refactor is the one task where the right amount of new behaviour is none.

## Scene 4: Pin it first
visual: terminal
file: recordings/lab09-refactor.txt
focus: 1-3 | 4-5 | 6-7
code:
```
> Read LAB.md and do what it asks, in its order: golden tests first, run them, commit;
  then refactor in small steps, running the tests after each step and committing when
  green. Show me the final test output. …
● apply_patch(tests/test_label_golden.py)
  └ Added 1 file(s): tests/test_label_golden.py …
● bash(git add tests/test_label_golden.py && git commit -m "test: pin waybill summary …
  └ [lab-09 e715802] test: pin waybill summary output
```

> The prompt gives the order. Golden tests first. Run them. Commit. Then
> small steps, with the tests after each.

> It writes the golden tests. They record what the function prints today, as
> exact text.

> And it commits them. Now there is a line to go back to.

## Scene 5: Small steps
visual: terminal
file: recordings/lab09-refactor.txt
focus: 1-2 | 3-4 | 5-6
code:
```
● apply_patch(waybill/label.py)
  └ Modified 1 file(s): waybill/label.py …
● bash(git add waybill/label.py && git commit -m "refactor: isolate summary option …
  └ [lab-09 98c606b] refactor: isolate summary option handling …
● bash(git diff --check && git add waybill/label.py tests/test_label_golden.py && git …
  └ [lab-09 5398d34] refactor: split summary rendering into helpers
```

> Then the refactor. A change to the one file.

> Tests green, and a commit. Option handling, pulled out.

> Another step. Another commit. Rendering, split into helpers. If a step had
> gone red, the move is back, not forward. Back to the last commit, and a
> smaller step.

## Scene 6: The check
visual: terminal
focus: 1-3 | 4-5 | 6-8
code:
```
$ uv run tools/lab.py check 09
✔ tests/test_label_golden.py exists
✔ The project's own tests pass, yours included
✔ Your golden tests notice when the output changes
✔ The summary is identical to the original for 15,124 inputs
✔ render_summary() takes the same arguments
✔ Every function is short, with few branches
Lab 09: PASS (6/6)
```

> The check.

> It changes one word in a copy of the summary, and runs your golden tests.
> They have to notice. Then it compares old and new, on fifteen thousand
> inputs. Identical.

> Same arguments. Short functions. Pass.

## Scene 7: Your turn
visual: slide
title: Your turn: Lab 09
bullets:
- Golden tests, and a commit
- Small steps
- Red means back

> Your turn. Golden tests first, and a commit.

> Small steps.

> And when it goes red, go back. Try the rewind once, on purpose, so you
> know it when you need it. Next, from a change to a pull request.
