# Express delivery

## Rules

- Express costs one and a half times the base price, rounded half up to a cent.
- Surcharges are worked out as usual, on the express base: fuel is 12.5% of the new base. Insurance and the remote area fee do not change.
- Express is not available to remote areas. The quote is refused with a ValueError that says so.
- Express is available up to 10 kg of billable weight, 10 kg included. Heavier is refused with a ValueError.
- The first line of an express quote is labelled "Base (express)".

## Interface

- `quote(parcel, postcode, insured_value_cents=0, price=base_price, service="standard")`
- `waybill quote --service express`. The default is `standard`. Any other value is an error.

## Out of scope

- Manifests.

## Steps

1. `service` on `quote()`, the express base and its label, with tests.
2. The two refusals, with tests.
3. `--service` on the command line, with a test.
