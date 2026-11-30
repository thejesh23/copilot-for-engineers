# Express delivery: the product owner's answers

Keep this page out of the lab folder. Give an answer when Copilot asks the
question. If it never asks, that is worth noticing: decide whether to tell it
anyway.

| If asked | Answer |
|---|---|
| What does express cost? | One and a half times the base price, rounded half up to a cent. |
| And the surcharges? | Worked out as usual, on the express base. Fuel is 12.5% of the new base. Insurance and the remote fee do not change. |
| Is it available everywhere? | Not to remote areas. Refuse the quote with an error that says so. |
| Any weight limit? | Billable weight up to 10 kg, 10 kg included. Heavier is refused with an error. |
| How does a customer ask for it? | `waybill quote --service express`. The default is `standard`. Anything else is an error. |
| How does the code ask for it? | `quote(parcel, postcode, insured_value_cents=0, price=base_price, service="standard")`. |
| What does the quote show? | The first line is labelled `Base (express)` instead of `Base`. |
| Manifests? | Not now. Out of scope. |
| The old v1 tariff? | Express works with whatever base price the tariff gives. |
