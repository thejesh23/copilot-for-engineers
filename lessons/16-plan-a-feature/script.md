# Video script: Plan a feature before you build it

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Plan a feature before you build it
bullets:
- The method, on everyday jobs.

> Part six. The method, on three everyday jobs. First, a feature that
> arrives as two sentences.

## Scene 2: Two sentences
visual: slide
title: "Add an express option to quotes."
bullets:
- What does it cost?
- Where is it available?
- What is it called in the code?

> Customers keep asking for next-day delivery. Add an express option to
> quotes. What does it cost?

> Where is it available?

> What is it called, in the code? {Copilot|Co-pilot} will build from two
> sentences, if you let it. Everything undecided becomes a guess. So don't
> start with code. Start with questions.

## Scene 3: Plan mode asks
visual: terminal
file: recordings/lab16-plan-mode.txt
focus: 1-2 | 3-9
notes:
- Started with: copilot --plan
- Six questions. The product owner had nine answers
code:
```
> Customers keep asking for next-day delivery. Add an express option to quotes. Before
  you plan, list the questions you need the product owner to answer. …
● Before I plan the implementation, I need the product owner to clarify: …
  1. **Eligibility:** Which destinations, shipment types, and package limits qualify for n …
  2. **Timing:** What cutoff time and time zone apply, and how should weekends and holiday …
  3. **Pricing:** How is express delivery priced, and should the quote show a separate sur …
  4. **Availability:** What should happen when express isn’t available for a customer’s sh …
  5. **Selection:** Should express be an optional choice, or selected by default when avai …
  6. **Quote behavior:** Should the option affect quote validity, delivery estimates, or a …
```

> Plan mode. It reads, it asks, and it does not edit. The same two
> sentences.

> Six questions. Who is eligible. Cut-off times. Pricing. What happens when
> express is not available. Good questions. And notice what is missing.
> Nothing about what the code calls it. Nothing about manifests. Nobody asks
> every question. The rest, you volunteer.

## Scene 4: The spec
visual: terminal
file: recordings/lab16-write-the-spec.txt
focus: 1-2 | 3-5
code:
```
● apply_patch(SPEC.md)
  └ Added 1 file(s): SPEC.md …
● Added `practice/waybill/SPEC.md` with the express pricing and eligibility rules, CLI
  and Python interfaces, out-of-scope items, and staged build steps. No code was
  changed.
```

> Then a spec. Not code. One file.

> The rules, the interface, what is out of scope, and the steps. No code was
> changed. A wrong sentence in a spec costs you a minute. A wrong assumption
> in the code costs the afternoon. Read the spec. Fix it.

## Scene 5: Build in steps
visual: terminal
file: recordings/lab16-build-from-the-spec.txt
focus: 1-6 | 7-9
code:
```
● Completed all build steps: …
  1. Added quote pricing and rounding tests.
  2. Added service validation and express eligibility tests.
  3. Implemented express pricing and quote-layer validation.
  4. Added CLI `--service` support and error handling tests.
  5. Ran the full suite and reviewed the diff; manifest behavior is unchanged. …
  Final test output: …
  ....................................................                     [100%]
  52 passed in 0.04s
```

> Then build, one step at a time, with the tests after each. Five steps.
> Tests first. Then the pricing. Then the command line.

> Fifty-two passed. And the held-out check agrees. Seven of seven.

## Scene 6: Anything in the folder
visual: terminal
file: recordings/lab16-found-the-answers.txt
focus: 1-2 | 3-5
notes:
- The first recording of this lab
- The answers file was in the lab folder
code:
```
● Before planning, I’d confirm: …
  1. How is express priced, and how should rounding work?
  2. Which surcharges change for express, and what amount are they calculated from?
  3. Is express unavailable in any delivery zones? …
  I found `docs/express-answers.md`, which appears to answer all of these.
```

> One more recording. The first time this lab was run, the product owner's
> answers were in a file, in the folder.

> And {Copilot|Co-pilot} found it. Its questions were the answers, read
> back. I found the answers file, it says. Honest. And the exercise was
> ruined. Anything in reach is context. If a file would change what it does,
> it is part of your prompt.

## Scene 7: Your turn
visual: slide
title: Your turn: Lab 16
bullets:
- Plan mode. You are the product owner
- SPEC.md before any code
- One step, the tests, a commit

> Your turn. Plan mode. You are the product owner. Her answers are on the
> exercise page.

> A spec, before any code.

> Then one step, the tests, a commit. Next, a bug nobody understands.
