# Waybill

Run the tests with `uv run pytest -q` from this directory.

## Decisions that are not in the code

- Discounts apply to base prices only. Fuel, remote area and insurance are never discounted.
- A manifest discount is worked out once, on the sum of the base prices, and rounded half up to a cent. Not per parcel.
- Money is whole cents and weights are whole grams, as integers.
