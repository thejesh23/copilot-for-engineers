# Video script: Tell Copilot what it can't see

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Tell Copilot what it can't see
bullets:
- The first reason a session goes wrong.

> There are four reasons a session goes wrong. This is the first.
> {Copilot|Co-pilot} could not see something.

## Scene 2: Code, not meetings
visual: slide
title: It reads your code. Not your meetings.
bullets:
- A spec says: 5% off for ten parcels or more
- 5% of what? Rounded when?
- The team decided. In a meeting.

> Lab four asks for a volume discount. Five percent off, for ten parcels or
> more.

> Five percent of what? Rounded when? The spec does not say.

> The team decided both, in a meeting. {Copilot|Co-pilot} was not in the
> meeting. And it does not stop to ask. Watch.

## Scene 3: It guesses
visual: terminal
file: recordings/lab04-without-decisions.txt
focus: 1 | 2-6 | 7
code:
```
> Read LAB.md and docs/specs/volume-discount.md and build the feature. Show me the test ou …
● Implemented `volume_discount`: manifests under 10 parcels get no discount; otherwise
  it applies 5% to the combined quote totals, including surcharges, rounding half up.
  Added a test for the exact result. The meeting decisions weren’t provided, so
  `.github/copilot-instructions.md` records these as assumptions and notes they should
  be replaced if the team’s decisions become available. …
  ============================== 45 passed in 0.06s ==============================
```

> The prompt. Read the brief and the spec, build the feature, show me the
> test output.

> And the report. It took five percent of the quote totals, including
> surcharges. That is a guess. A reasonable one. And it says so, honestly.
> The meeting decisions were not provided.

> Forty-five passed.

## Scene 4: The check
visual: terminal
focus: 1 | 2-4
code:
```
$ uv run tools/lab.py check 04
✔ The project's own tests pass
✘ Held-out cases pass (the two decisions from the meeting)
    E       AssertionError: assert 253 == 225
```

> Run the check.

> The project's tests pass. The held-out cases do not. The team's answer for
> ten small parcels is two dollars twenty-five. The guess gives two
> fifty-three. Every customer, overcharged or undercharged, by a rule nobody
> chose.

## Scene 5: Write it down
visual: code
file: .github/copilot-instructions.md
lang: text
focus: 1-3 | 5-7
code:
```
# Waybill

Run the tests with `uv run pytest -q` from this directory.

## Decisions that are not in the code

- Discounts apply to base prices only. Fuel, remote area and insurance are never discounted.
- A manifest discount is worked out once, on the sum of the base prices, and rounded half up.
```

> So write it down, where every session will read it. A file called
> {copilot-instructions.md|co-pilot instructions}, in the dot github folder.
> First, the command that runs the tests.

> Then the decisions that are not in the code. Base prices only. Worked out
> once, on the sum. Plain sentences.

## Scene 6: The same prompt again
visual: terminal
file: recordings/lab04-with-decisions.txt
focus: 1-2 | 3-6
code:
```
● view(.github/copilot-instructions.md)
  └ # Waybill …
● Implemented `volume_discount`: manifests with at least 10 parcels get 5% off the sum
  of base prices, rounded once to the nearest cent; surcharges are excluded. Added a
  test for surcharge exclusion and aggregate rounding. The existing `.github/copilot-
  instructions.md` already records the test command and team decisions, and is under 30
  lines.
```

> The same prompt, in a new session. This time it reads the instructions
> file.

> And the report. Five percent off the sum of base prices, rounded once,
> surcharges excluded. The check passes. Nothing about the model changed.
> Only what it could see.

## Scene 7: What earns a line
visual: slide
layout: cards
title: What earns a line
bullets:
- Keep | The test command. Decisions made elsewhere. Conventions that differ.
- Cut | The file layout. What the code already says. Capital letters.

> The file is read at the start of every session. So every line has to earn
> its place. Keep what {Copilot|Co-pilot} cannot find in the code. The test
> command. Decisions made somewhere else.

> Cut what the code already says. And don't shout. A plain sentence works.

## Scene 8: Your turn
visual: slide
title: Your turn: Lab 04
bullets:
- The two decisions are on the exercise page
- Pass them on, and build the feature
- Keep the instructions file under 30 lines

> Your turn. The two decisions are on the exercise page, not in the lab
> folder. Pass them on, and build the feature.

> Keep the file under thirty lines. Next, the second reason. It had no check
> to run.
