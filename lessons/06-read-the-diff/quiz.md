# Quiz 06

**1. Name three of the five ways a change is wrong while its tests pass.**

<details><summary>Answer</summary>

Tests weakened; hard-coded for the one example; scope creep; a swallowed
error; wrong behaviour (near the request, not the request).
</details>

**2. A diff changes `== 150` to `>= 100` in an existing test. What does that
tell you?**

<details><summary>Answer</summary>

The test was loosened in the same change as the code it tests. It now passes
for wrong values too, so it no longer checks the change. Reject, and ask for
the exact assertion.
</details>

**3. Why read the tests before the code?**

<details><summary>Answer</summary>

Because "the tests pass" is only worth something if the tests still mean what
they meant. A changed or removed test is the cheapest way to get a green
suite.
</details>

**4. Why ask a fresh session or a separate reviewer agent, and not the
session that wrote the change?**

<details><summary>Answer</summary>

The session that wrote it has the same blind spots it had while writing, and
tends to agree with itself. A reviewer that starts from the request and the
diff has no stake in the change.
</details>
