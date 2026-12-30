# Video script: A second reviewer, not the last one

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: A second reviewer, not the last one
bullets:
- Copilot code review.

> {Copilot|Co-pilot} can review a change in under a minute. It reads every
> line. It does not get tired at file thirty. And it knows nothing about
> your project, except what is written down.

## Scene 2: Three places
visual: slide
layout: cards
title: Three places to ask
bullets:
- In the terminal | /review, on your own changes | Every plan
- In VS Code | Select, right-click, Review | Every plan
- On a pull request | Request Copilot as a reviewer | Not on Copilot Free

> Three places to ask. In the terminal, {/review|slash review}, on your own
> changes.

> In the editor. Select the code, right-click, review.

> And on a pull request, on GitHub, where you request {Copilot|Co-pilot}
> like any other reviewer.

## Scene 3: A real review
visual: terminal
file: recordings/pr-review-volume-discount.txt
focus: 1-3 | 4-7
code:
```
> Pull request #2: Add the volume discount for manifests
> Implements docs/specs/volume-discount.md: a manifest with ten or more parcels gets 5% off.
> Tested with `uv run pytest -q`: 45 passed. …
● copilot-pull-request-reviewer[bot] left a "Commented" review: 🟡 Changes recommended
  The discount calculation incorrectly includes ineligible charges, rounds per parcel
  instead of once on the combined base amount, and excludes eligible ten-parcel
  manifests.
```

> A real one. A teammate's pull request. The volume discount, from lab
> four. Tested. Forty-five passed.

> And the review. Changes recommended. The discount includes charges it
> should not, rounds per parcel, and leaves out manifests of exactly ten.
> Three real problems, behind a green test suite.

## Scene 4: Where did it learn the rule?
visual: terminal
file: recordings/pr-review-volume-discount.txt
focus: 1-3 | 4-6
notes:
- "only base prices are eligible" is not in the code
- It is in .github/copilot-instructions.md
code:
```
● waybill/discount.py, line 12
  Using `total_cents` discounts fuel, remote-area and insurance charges, although only
  base prices are eligible. Rounding each parcel separately with `round` also gives
  incorrect amounts: even with base-only quotes, eleven 450-cent bases produce 242 cents
  instead of 248 cents. Sum the `Base` lines across the manifest, then call
  `waybill.money.percent(base_cents, 500)` once for integer, half-up rounding.
```

> Read this comment closely. Using total cents discounts fuel, remote area
> and insurance, although only base prices are eligible.

> Only base prices are eligible. That is not in the code. It is the team's
> decision, from the instructions file in lesson four. A reviewer who does
> not know the rules can only check the code against itself. Written down,
> your decisions become review criteria.

## Scene 5: Check its numbers
visual: terminal
focus: 1 | 2
notes:
- Eleven parcels with a base price of 4.50
- The code's answer, then the right one
code:
```
$ uv run python -c "print(11*round(450*0.05), (4950*500+5000)//10000)"
242 248
```

> The comment also gives two numbers. Two hundred and forty-two, where two
> forty-eight is right. Before you repeat a reviewer's numbers, run them.

> Two forty-two. Two forty-eight. It was right. Now you know.

## Scene 6: What it did not say
visual: slide
title: Right, fussy, or wrong
bullets:
- Must fix: a real problem
- A nit: true, and harmless
- Mistaken: wrong about the code or the spec
- And one thing nobody's comment said

> Every review comment, from a person or a model, is one of three things. A
> real problem.

> A nit. True, and harmless.

> Or mistaken. Wrong about the code, or about the spec.

> And notice what this review did not say. Nothing tests exactly ten
> parcels. The number the spec names. A person saw that. Reviewers comment
> on what is in the diff, more readily than on what is missing.

## Scene 7: Not the last one
visual: slide
title: One more reader. Not the owner.
bullets:
- It comments. By default, it does not approve
- A person still decides
- Review before the pull request, too

> On a pull request, {Copilot|Co-pilot} leaves comments. By default it does
> not approve, and it does not block.

> A person still decides.

> And don't wait for the pull request. Run a review on your own change
> first. It costs your teammates nothing.

## Scene 8: Your turn
visual: slide
title: Your turn: Lab 15
bullets:
- Review the change yourself first
- Then ask Copilot
- Triage six comments, and fix what is real

> Your turn. Review the change yourself, first.

> Then ask {Copilot|Co-pilot}.

> Then triage six comments. Two of them are the ones you just saw. And fix
> what is real. Next, the method, on everyday jobs.
