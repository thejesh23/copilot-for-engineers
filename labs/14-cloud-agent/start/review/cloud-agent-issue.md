# Issue #1: A parcel at the top of a weight band is charged the next band's price

## What is wrong

`python -m waybill quote --weight 2000 --to 110001` prints a base price of 11.00. The price list (`data/tariffs/2026.csv`) says "up to 2 kg" is 7.00 in zone A. A parcel of 1999 g gets 7.00.

## What done looks like

- [ ] A parcel that weighs exactly a band's limit pays that band's price, in every band and zone.
- [ ] A 30 kg parcel is accepted. 30,001 g is still "too heavy".
- [ ] A regression test in `tests/test_rates_regression.py` that fails before the fix and passes after.
- [ ] `uv run pytest -q` passes.

## Where to look

`waybill/rates.py`, the function `base_price`.

## Out of scope

Do not edit anything under `data/tariffs/`. The price list is right; the code that reads it is wrong.
