# Waybill

Quotes for sending parcels. Python, managed with uv.

Run the tests with `uv run pytest -q` before you say a change is done, and show the output.

## Decisions that are not in the code

- Money is whole cents and weights are whole grams, as integers. No floats for either.
- Rounding is half up, with `waybill.money.percent`.
- Discounts apply to base prices only. Fuel, remote area and insurance are never discounted.
- A manifest discount is worked out once, on the sum of the base prices, then rounded. Not per parcel.
- Files in `data/tariffs/` are signed-off price lists. They are never edited.
