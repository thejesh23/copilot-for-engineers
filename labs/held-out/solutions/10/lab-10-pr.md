# Charge a parcel at the top of a weight band that band's price

A parcel weighing exactly 2 kg was quoted the "up to 5 kg" price, 11.00 where the price list says 7.00. The same happened at the top of every band, and a 30 kg parcel was refused as too heavy.

`base_price` compared with `<`, so a weight equal to a band's limit fell through to the next band. It now uses `<=`. The price list in `data/tariffs/` is unchanged.

Tested with `uv run pytest -q`: 49 passed, including a new test for the top of each band that fails on the old code.

Fixes #27.

I used GitHub Copilot to find the comparison and draft the test. I read the diff and ran the tests myself.
