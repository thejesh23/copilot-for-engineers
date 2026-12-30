# Video script: Give Copilot a check to run

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Give Copilot a check to run
bullets:
- The second reason a session goes wrong.

> The second reason a session goes wrong. It had no check to run. The loop
> ends with verify. With nothing to verify against, that becomes, it looks
> right to me.

## Scene 2: The bug report
visual: terminal
file: recordings/lab05-check-first.txt
focus: 1-3 | 4-7
code:
```
> Read ISSUE.md. First write a regression test in tests/test_rates_regression.py that
  fails because of this bug. Run it and show me the failure. Only then fix the bug, and
  show me the whole suite passing. …
● view(ISSUE.md)
  └ # A 2 kg parcel is quoted at the 5 kg price
    **What I did**
    A customer brought a parcel that weighs exactly 2 kg, going across town.
```

> A depot reports a bug. A two kilogram parcel is charged the five kilogram
> price. Here is the prompt. Write a test that fails because of this bug.
> Show me the failure. Only then fix it.

> It reads the report first.

## Scene 3: Red
visual: terminal
file: recordings/lab05-check-first.txt
focus: 1-2 | 3-6
code:
```
● apply_patch(tests/test_rates_regression.py)
  └ Added 1 file(s): tests/test_rates_regression.py …
● bash(uv run pytest tests/test_rates_regression.py -q)
  └ F                                                                        [100%]
    =================================== FAILURES =================================== …
    (exit code 1)
```

> It adds the regression test. Nothing else yet.

> And runs it. It fails. Exit code one. Good. Now we know the test can say
> no. A test that has never failed has proved nothing.

## Scene 4: Green
visual: terminal
file: recordings/lab05-check-first.txt
focus: 1-2 | 3-5 | 6-9
code:
```
● apply_patch(waybill/rates.py)
  └ Modified 1 file(s): waybill/rates.py …
● bash(uv run pytest)
  └ ============================= test session starts ============================== …
    ============================== 43 passed in 0.04s ============================== …
● Added the regression test first. Before the fix, `uv run pytest
  tests/test_rates_regression.py -q` failed: at exactly 2,000 g it returned **1,100¢**
  instead of **700¢**. …
  Changed the band check to include its maximum weight. Afterward, `uv run pytest` passed: …
```

> Now the fix. One file.

> The whole suite. Forty-three passed.

> And the report says what failed before, at exactly two thousand grams, and
> what it changed. A command, and its output. That is evidence.

## Scene 5: The check
visual: terminal
focus: 1 | 2-4 | 5-8
code:
```
$ uv run tools/lab.py check 05
✔ tests/test_rates_regression.py exists
✔ Your regression test fails on the old code
✔ Your regression test passes on your code
✔ The project's own tests pass
✔ The signed-off price list is unchanged
✔ Held-out cases pass (every band edge, both sides of it, other zones, too heavy)
Lab 05: PASS (6/6)
```

> The lab's check does what a careful reviewer does.

> It puts the old code back under the new test. The test must fail there.

> It confirms nobody edited the price list to make the numbers agree. And it
> tries every band edge, not only two kilograms.

## Scene 6: Your turn
visual: slide
title: Your turn: Lab 05
bullets:
- The failing test first
- See it fail
- Ask for the command and its output

> Your turn. The failing test first. See it fail, with your own eyes.

> Then the fix. And ask for the command and its output, not for adjectives.
> Next, reading the diff, when the tests already pass.
