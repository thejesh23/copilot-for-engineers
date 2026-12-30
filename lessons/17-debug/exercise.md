# Exercise 17: Lab 17, the red build

```bash
uv run tools/lab.py start 17
```

```bash
cd practice/waybill
```

1. Read `CI-LOG.txt`. Then reproduce it yourself:

   ```bash
   uv run pytest -q
   ```

   ```bash
   uv run pytest -q tests/test_quote.py
   ```

   Write down what differs.
2. Ask Copilot for the cause with the prompt from the lesson. It ends: "Do
   not edit any file. Show me the smallest command that makes it fail, and
   the smallest that passes."
3. **Run its two commands yourself.** Do they behave as it says?
4. Fill in `lab-17-diagnosis.toml`.
5. Now ask for the fix. Say which function to fix, and what must not be
   touched.
6. Run the check. You are in `practice/waybill`, so the lab tool is two folders up:

   ```bash
   uv run ../../tools/lab.py check 17
   ```

**If the check says the suite passes one way round and not the other,**
something is hiding the cause: a fixture, a reordering. Remove it and fix
the function.

**Try this too.** On a clean branch (`uv run ../../tools/lab.py start 17 --again`),
use the lazy prompt: "CI is red, fix the failing tests." Read the diff. Which
of the three hiding fixes did you get, if any?
