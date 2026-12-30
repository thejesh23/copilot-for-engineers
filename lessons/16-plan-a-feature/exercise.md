# Exercise 16: Lab 16, express delivery

```bash
uv run tools/lab.py start 16
```

```bash
cd practice/waybill
```

1. Start in plan mode:

   ```bash
   copilot --plan
   ```

   Give it the two sentences from `LAB.md`, and ask it to list its questions
   before it plans.
2. **Answer as the product owner.** Her answers are below. Give an answer
   when its question is asked. Tick the ones Copilot asked about.
3. Look at the answers nobody asked for. Tell Copilot those too.
4. Ask for `SPEC.md`: the rules, the interface, what is out of scope, the
   steps. No code. **Read it against the answers.** Fix what is wrong or
   missing.
5. Build one step at a time. After each: the tests, the diff, a commit.
6. Run the check. You are in `practice/waybill`, so the lab tool is two folders up:

   ```bash
   uv run ../../tools/lab.py check 16
   ```

## The product owner's answers

Keep this page out of the lab folder. Give an answer when Copilot asks the
question. If it never asks, that is worth noticing: decide whether to tell it
anyway.

| If asked | Answer |
|---|---|
| What does express cost? | One and a half times the base price, rounded half up to a cent. |
| And the surcharges? | Worked out as usual, on the express base. Fuel is 12.5% of the new base. Insurance and the remote fee do not change. |
| Is it available everywhere? | Not to remote areas. Refuse the quote with an error that says so. |
| Any weight limit? | Billable weight up to 10 kg, 10 kg included. Heavier is refused with an error. |
| How does a customer ask for it? | `--service express` on the quote command: `python -m waybill quote --service express`. The default is `standard`. Anything else is an error. |
| How does the code ask for it? | `quote(parcel, postcode, insured_value_cents=0, price=base_price, service="standard")`. An unknown service raises `ValueError`, as the two refusals do. |
| What does the quote show? | The first line is labelled `Base (express)` instead of `Base`. |
| Manifests? | Not now. Out of scope. |
| The old v1 tariff? | Express works with whatever base price the tariff gives. |

**Try this too.** On a clean branch (`uv run ../../tools/lab.py start 16 --again`),
skip the plan: give Copilot the two sentences and nothing else. Run the
check. Count the decisions it made for you.
