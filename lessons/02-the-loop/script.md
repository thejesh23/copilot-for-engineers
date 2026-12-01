# Video script: The loop: your first fix in code you didn't write

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: The loop
bullets:
- Your first fix in code you didn't write.

> Before you can check an agent's work, you need to know how it works. It is
> simpler than it looks. {Copilot|Co-pilot}, in agent mode, is a loop.

## Scene 2: Three phases
visual: slide
layout: steps
title: Gather, act, verify. Then again.
bullets:
- Gather context: read, search, run
- Take action: edit, run
- Verify: run the tests, read the output

> First, it gathers context. It reads files. It searches. It runs a command
> to see what happens.

> Then it takes action. It edits a file, or runs a command.

> Then it verifies. It runs the tests, and reads the output. Then round
> again, until the task is done. And you are in the loop too. You can stop it
> at any point.

## Scene 3: Model and harness
visual: slide
layout: cards
title: Two parts, two kinds of promise
bullets:
- The model | It reasons and decides. It usually does what you asked.
- The harness | Copilot CLI, or agent mode. Tools, prompts, hooks. It does what it is set to do, every time.

> Two words, for the rest of the course. The model reasons, and decides. It
> usually does what you asked.

> The harness is the program around the model. The tools, the permission
> prompts, the settings. The harness does what it is configured to do. Every
> time. Remember the difference. We will lean on it.

## Scene 4: The lab
visual: terminal
focus: 1-2 | 3-6
code:
```
$ uv run tools/lab.py start 02
$ cd practice/waybill
$ uv run pytest -q
E           ValueError: not a weight: '1.5kg'
FAILED tests/test_weight_units.py::test_parse_weight_accepts_kilograms
1 failed, 42 passed in 0.05s
```

> Now a real run. Start lab two, and go into the practice project.

> A depot says the tool refuses the weights their scales print. One point
> five kilograms. A test reproduces it. One failed.

## Scene 5: Gather
visual: terminal
file: recordings/lab02-first-fix.txt
focus: 1 | 2-3 | 4-9
code:
```
> Read LAB.md and do what it asks. When you are done, show me the test output as evidence. …
● view(LAB.md)
  └ # Lab 02: Your first fix in code you didn't write …
● glob(src/**/*.py)
  └ No files matched the pattern. …
● view(tests/test_weight_units.py)
  └ from waybill.weights import parse_weight …
● view(waybill/weights.py)
  └ """Weights are whole grams, as integers, everywhere inside Waybill."""
```

> The prompt is one sentence. Read the brief, do what it asks, and show me
> the test output as evidence. That last part matters. We will come back to
> it.

> It reads the brief.

> Then look. It guesses the code is in a source folder, and it guesses wrong.
> No files matched. So it looks again, finds the test, and reads the code. A
> wrong guess is normal. The loop corrects it. This is gathering context.

## Scene 6: Act and verify
visual: terminal
file: recordings/lab02-first-fix.txt
focus: 1-2 | 3-4 | 5-7
code:
```
● bash(uv run pytest tests/test_weight_units.py -q)
  └ F                                                                        [100%] …
● apply_patch(waybill/weights.py, tests/test_weight_units.py)
  └ Modified 2 file(s): waybill/weights.py, tests/test_weight_units.py …
● bash(uv run pytest)
  └ ============================= test session starts ============================== …
    ============================== 45 passed in 0.11s ==============================
```

> Before it changes anything, it runs the failing test. It wants to see the
> failure for itself.

> Then it acts. It patches the code.

> Then it verifies. It runs the whole suite, and all forty-five tests pass.

## Scene 7: Evidence
visual: terminal
file: recordings/lab02-first-fix.txt
focus: 1-2 | 3-6
code:
```
● Updated weight parsing to accept explicit `kg`/`g` units and convert to whole grams.
  The full suite passes: …
  ============================= test session starts ==============================
  collected 45 items
  ...
  ============================== 45 passed in 0.11s ==============================
```

> Here is its report. Read it like a reviewer. It says what changed. And
> notice, it did more than the test asked. The test has one example, in
> kilograms. The fix also accepts grams.

> Then the evidence. The real output, not just the words, all tests pass.

## Scene 8: The check
visual: terminal
focus: 1 | 2-5
code:
```
$ uv run tools/lab.py check 02
✔ The failing test is still there, unchanged
✔ The project's own tests pass
✔ Held-out cases pass (other units and spacing; bad input still rejected)
Lab 02: PASS (3/3)
```

> Is it right? Don't take its word. Run the check.

> Three things. The given test was not weakened. The project's own tests
> pass. And the held-out cases pass. Those are inputs the agent never saw.

## Scene 9: Another day
visual: terminal
file: recordings/lab02-kg-only.txt
notes:
- The same prompt, the same lab, another run
code:
```
● Implemented kilogram parsing with exact conversion to whole grams; `1.5kg` now parses as …
  
  Test evidence: `uv run pytest` — **43 passed**.
```

> Now the same prompt, on another day. This run handled kilograms, and
> nothing else. Its report says forty-three passed. And that is true.

## Scene 10: Not yet
visual: terminal
focus: 1 | 2-4
code:
```
$ uv run tools/lab.py check 02
✘ Held-out cases pass (other units and spacing; bad input still rejected)
    E               ValueError: not a weight: '750g'
Lab 02: not yet (2/3)
```

> So run the check.

> Not yet. Seven hundred and fifty grams is still not a weight. Both reports
> sounded equally sure. That is why you check.

## Scene 11: Your turn
visual: slide
title: Your turn: Lab 02
bullets:
- Watch the first minute
- Read the diff before you believe "done"
- Run the check

> Your turn. Start lab two. Watch the first minute. See what it reads, and
> what it runs.

> When it says done, read the diff before you believe it.

> Then run the check. Next, we use the same loop to read code, before
> changing any.
