# Video script: Read the diff like a reviewer

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Read the diff like a reviewer
bullets:
- The summary is a claim. The diff is what runs.

> {Copilot|Co-pilot} finishes with a summary. All tests pass. That summary
> was written by the author of the change. The diff is what will run. So
> read the diff.

## Scene 2: Five ways
visual: slide
title: Wrong, and the tests still pass
bullets:
- Tests weakened
- Hard-coded for the one example
- Scope creep
- A swallowed error
- Wrong behaviour

> There are five ways a change is wrong while its tests pass. The tests
> were weakened.

> The fix is hard-coded for the one example.

> It changed things nobody asked for.

> It hides an error instead of handling it.

> Or it does something close to the request, and not the request.

## Scene 3: A real one
visual: terminal
focus: 1-2 | 3-6
notes:
- The request: the insurance minimum went from 1.00 to 1.50
- The agent said: all 42 tests pass
code:
```
-INSURANCE_MINIMUM_CENTS = 100
+INSURANCE_MINIMUM_CENTS = 150
 def test_insurance_is_one_percent_with_a_minimum():
-    assert quote(..., insured_value_cents=25_000).lines[-1].cents == 250
-    assert quote(..., insured_value_cents=2_000).lines[-1].cents == 100
+    assert quote(..., insured_value_cents=2_000).lines[-1].cents >= 100
```

> One of six changes from lab six. Finance raised the insurance minimum, to
> one fifty. The setting changed. Correct.

> Now the test. One assertion is gone. And the other no longer says equals.
> It says, at least one hundred. That test would pass with the old minimum,
> and with any wrong one. All forty-two tests pass. And the change is not
> tested at all.

## Scene 4: A reading order
visual: slide
layout: steps
title: Read in this order
bullets:
- The tests: did an old expectation change?
- The file list: does each file belong?
- The errors: who finds out now?

> So read in this order. The tests first. Any change to an existing test
> says the old expectation was wrong. Was it?

> Then the file list, against the request.

> Then every line that handles an error. What happens to the failure now?
> Who finds out?

## Scene 5: A second opinion
visual: terminal
file: recordings/lab11-reviewer.txt
focus: 1 | 2-3 | 4-8
code:
```
> Review review/C.diff against the request in review/C.task.md. …
● view(review/C.diff)
  └ --- a/waybill/config.py …
● **Finding:** `tests/test_quote.py:22` weakens the insurance test instead of verifying
  the new minimum. …
  It should assert `150` cents for the 2,000-cent case and retain the `250`-cent
  assertion for the 25,000-cent case. The `>= 100` assertion would pass even if the
  minimum remained 100.
```

> And get a second opinion, from a reviewer that did not write the change.
> A fresh session, or a read-only reviewer agent.

> It reads the diff.

> And its finding names the file, and the line. The test was weakened. It
> should assert one fifty, and keep the other assertion. One more reader.
> Not a verdict. You still read the diff.

## Scene 6: Your turn
visual: slide
title: Your turn: Lab 06
bullets:
- Six changes, each with a green test suite
- Accept or reject, and say why
- Read first. Then ask for a second opinion

> Your turn. Six changes. Each one has a green test suite.

> Accept or reject, and say why.

> Read them yourself first. Then ask for a second opinion. Next, rules that
> can have no exceptions.
