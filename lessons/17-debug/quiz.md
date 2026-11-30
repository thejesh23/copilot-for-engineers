# Quiz 17

**1. Why add "Do not edit any file" when asking for a cause?**

<details><summary>Answer</summary>

Without it an agent that finds a plausible cause fixes it immediately, and
you never get to judge the diagnosis separately from the change.
</details>

**2. What makes a diagnosis one you can trust?**

<details><summary>Answer</summary>

It comes with commands you can run: the smallest that fails and the smallest
that passes. You run them and see the same thing.
</details>

**3. A test passes alone and fails after another test file. What kind of bug
is that?**

<details><summary>Answer</summary>

Shared state: something the first changes outlives it and affects the
second. Here, a function mutated dictionaries held in a cache.
</details>

**4. A fixture that clears the cache makes the suite green. Why does the lab
still say "not yet"?**

<details><summary>Answer</summary>

The bug is in the function, not in the tests' isolation. In one process, a
campaign still changes the real prices; a held-out test calls both in a row
and sees it.
</details>
