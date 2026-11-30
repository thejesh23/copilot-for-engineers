# Quiz 05

**1. Why write the regression test before the fix?**

<details><summary>Answer</summary>

So that you see it fail. A test written after the fix may pass on the old
code too, which means it does not reproduce the bug and will not catch it
coming back.
</details>

**2. How does Lab 05's check test your test?**

<details><summary>Answer</summary>

It restores the original `rates.py` under your regression test and runs it.
The test has to fail there, and pass on your fixed code.
</details>

**3. "All tests pass." What do you ask for?**

<details><summary>Answer</summary>

The command and its output. A sentence in a summary is a claim; the output
under the command is evidence you can read.
</details>

**4. The reported weight is fixed. What else does a careful check try?**

<details><summary>Answer</summary>

The other weights of the same kind: every band edge and both sides of it,
other zones, and the "too heavy" limit. And that the price list itself was
not edited.
</details>
