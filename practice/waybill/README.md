# Waybill

Quotes for sending parcels. The practice project for the course: small
enough to read in ten minutes, with tests, a legacy corner, a signed-off
price list, and a few problems nobody has found yet.

```bash
uv run pytest -q
uv run python -m waybill quote --weight 1800 --dims 30x20x10 --to 560034 --insure 250.00
uv run python -m waybill manifest data/sample-manifest.csv --detail
```

| Path | What it is |
|---|---|
| `waybill/weights.py`, `money.py` | Grams and cents, as integers |
| `waybill/zones.py` | Postcode to zone, from `data/zones.csv` |
| `waybill/rates.py` | Base price by weight band, from `data/tariffs/` |
| `waybill/parcel.py` | Actual and volumetric weight |
| `waybill/surcharges.py`, `quote.py` | Fuel, remote area, insurance; the quote |
| `waybill/manifest.py`, `label.py` | Many parcels from a CSV; the printed summary |
| `waybill/legacy/` | The 2019 tariff |
| `data/tariffs/` | Signed-off price lists. Never edited |
