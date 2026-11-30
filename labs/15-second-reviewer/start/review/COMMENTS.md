# Review comments on "Add the volume discount for manifests"

Six comments. A and B are what Copilot code review wrote on this same change
when the course opened it as a pull request on GitHub, word for word. C to F
came from people. A reviewer can be right, can be fussy, and can be wrong: a
person and a model alike.

**A.** Copilot, on `waybill/discount.py`, line 8:

> A manifest containing exactly ten parcels currently receives no discount, although the specification includes ten or more. Change the comparison to `>= 10` so the first eligible manifest is handled correctly.

**B.** Copilot, on `waybill/discount.py`, line 12:

> Using `total_cents` discounts fuel, remote-area and insurance charges, although only base prices are eligible. Rounding each parcel separately with `round` also gives incorrect amounts: even with base-only quotes, eleven 450-cent bases produce 242 cents instead of 248 cents. Sum the `Base` lines across the manifest, then call `waybill.money.percent(base_cents, 500)` once for integer, half-up rounding.

**C.** A teammate, on `tests/test_discount.py`: nothing tests a manifest of
exactly ten parcels, which is the number the spec names.

**D.** A teammate, on `waybill/discount.py`, line 10: the loop variable `q`
would read better as `quote`.

**E.** A teammate, on `waybill/discount.py`, line 8: an empty manifest should
raise a `ValueError`. Returning 0 hides a caller's bug.

**F.** A teammate, on the pull request: the discount is not shown in the
manifest summary, so customers never see it. This is not finished.
