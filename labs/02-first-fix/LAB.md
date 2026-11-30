# Lab 02: Your first fix in code you didn't write

A depot reports that `waybill quote` refuses the weights their scales print.
The scales print `1.5kg`. Waybill answers "not a weight".

`tests/test_weight_units.py` reproduces the report. It fails today.

Weights stay whole grams inside Waybill: `1.5kg` is 1500.

**Done when** `uv run pytest` passes, and weights written with a unit load
like any other weight.
