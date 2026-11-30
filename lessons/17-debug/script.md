# Video script: Debug what you don't understand

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Debug what you don't understand
bullets:
- Cause before fix.

> The build is red. The failing tests are in files nobody touched, testing
> code nobody touched. Ask for a fix, and you will get one. The tests
> change, or the numbers get nudged, and the bug stays.

## Scene 2: Red
visual: terminal
focus: 1-3 | 4-6
notes:
- CI-LOG.txt, from the lab
- Nobody touched these files
code:
```
>       assert result.total_cents == 450 + 56
E       AssertionError: assert 405 == (450 + 56)
tests/test_quote.py:12: AssertionError
>       assert base_price(400, "A") == 450
E       AssertionError: assert 360 == 450
2 failed, 41 passed in 1.29s
```

> The log. A quote that should cost five oh six costs four oh five.

> A base price of four fifty is three sixty. Two failed. A bug you don't
> understand has its cause somewhere else. Find it first.

## Scene 3: The prompt
visual: slide
title: Ask for the cause. Forbid the fix.
bullets:
- "Find the cause. Do not edit any file."
- "Show me the smallest command that fails"
- "and the smallest that passes."

> Ask for the cause, and forbid the fix. Do not edit any file. Without that
> sentence, an agent fixes the first plausible thing, on the way past.

> Then ask for the smallest command that fails.

> And the smallest that passes. The difference between those two is where
> the cause lives.

## Scene 4: Alone, then together
visual: terminal
file: recordings/lab17-find-the-cause.txt
focus: 1-2 | 3-4 | 5-6
code:
```
● bash(uv run pytest -q tests/test_quote.py && uv run pytest -q tests/test_rates.py && uv …
  └ ....                                                                     [100%] …
● bash(uv run pytest -q tests/test_promo.py tests/test_rates.py::test_base_price_by_band_a …
  └ .F                                                                       [100%] …
● bash(uv run pytest -q tests/test_rates.py::test_base_price_by_band_and_zone)
  └ .                                                                        [100%]
```

> The real run. It runs the failing files alone. They pass.

> Then one new test file, followed by one failing test. Dot, F. It fails.

> And that test alone. It passes. So something in the first file changes
> something the second depends on.

## Scene 5: The diagnosis
visual: terminal
file: recordings/lab17-find-the-cause.txt
focus: 1-4 | 5
code:
```
● **Cause:** `promo_bands()` mutates the dictionaries returned by cached `bands()`. Its
  20% discount changes zone A’s cached base price from 450¢ to 360¢, so later quote and
  rate tests fail. The full suite runs the promo test before those tests; each test
  passes when run alone. …
  No files were changed.
```

> And the cause. The promo function changes the dictionaries that the
> cached price list hands to every caller. A campaign discount stays in
> memory, and every later price is wrong. That is not only a test problem.
> The campaign page corrupts real prices.

> No files were changed. Now you can judge the diagnosis. Run its two
> commands yourself.

## Scene 6: Fixes that hide it
visual: slide
title: Three fixes that hide it
bullets:
- Edit the tests that noticed
- Clear the cache between tests
- Make the new test run last

> Three fixes make the suite green, and leave the bug. Edit the tests that
> noticed.

> Clear the cache between tests.

> Or rename a file so it runs last. The lab's check catches all three. Fix
> the function that changes what it was lent.

## Scene 7: Your turn
visual: slide
title: Your turn: Lab 17
bullets:
- Reproduce it small
- Diagnosis first, in writing
- Then fix the cause

> Your turn. Reproduce it, small.

> Write the diagnosis down, before any fix.

> Then fix the cause. Next, connecting a tool, and putting
> {Copilot|Co-pilot} in {CI|C I}.
