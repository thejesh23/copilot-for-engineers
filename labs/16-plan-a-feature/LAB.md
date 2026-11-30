# Lab 16: Plan a feature before you build it

The product owner sent two sentences:

> Customers keep asking for next-day delivery. Add an express option to quotes.

That is not enough to build from, and Copilot will build from it anyway if
you let it. Don't.

1. **Plan first.** Start in plan mode (`Shift+Tab`, or `copilot --plan`).
   Give it the two sentences. It will ask questions.
2. **You are the product owner.** Her answers are in the lesson's exercise
   page, not in this repository: Copilot reads everything here. Give an
   answer when it is asked for. Notice which questions Copilot did not ask.
3. **Write the spec.** Have Copilot write `SPEC.md`: the rules, the
   interface, what is out of scope, and the steps it will build in. Read it.
   Fix it. No code yet.
4. **Build in steps.** One step, the tests, your review, a commit. Then the
   next.

**Done when** `SPEC.md` exists, `uv run pytest` passes, and express quotes
follow every one of the product owner's answers.
