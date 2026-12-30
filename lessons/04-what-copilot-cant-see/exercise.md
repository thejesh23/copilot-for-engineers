# Exercise 04: Lab 04, the volume discount

```bash
uv run tools/lab.py start 04
```

```bash
cd practice/waybill
```

## The two decisions from the meeting

These are here, and not in the lab folder, on purpose. Copilot cannot read
this page. You have to pass them on.

1. **The 5% is taken from base prices only.** Fuel, the remote area fee and
   insurance are never discounted.
2. **It is worked out once**, on the sum of the base prices of the whole
   manifest, and rounded half up to a cent. Not parcel by parcel.

## Do it twice

1. **First without the decisions.** Start a session and ask for the feature
   from `LAB.md` and the spec. Run the check. You are in
   `practice/waybill`, so the lab tool is two folders up:

   ```bash
   uv run ../../tools/lab.py check 04
   ```

   Read what the held-out cases say. Which guess did Copilot make?
2. **Start clean.** Commit the first attempt, then get the lab again on a
   new branch, so the second run does not start from the first one's code:

   ```bash
   git add -A
   ```

   ```bash
   git commit -m "Lab 04, without the decisions"
   ```

   ```bash
   uv run ../../tools/lab.py start 04 --again
   ```

3. **Then with them.** Write `.github/copilot-instructions.md` in
   `practice/waybill`: the test command, and the two decisions, in plain
   sentences. Check that Copilot will load it:

   ```bash
   copilot instruction list
   ```

   Start a **new** session (instructions are read when a session starts) and
   ask again. Run the check again.

The check also reads your instructions file: under 30 lines, no shouting, no
tour of the file layout.

**Try this too.** Put one decision in the prompt instead of the file, and ask
yourself which sessions will know it next week.
