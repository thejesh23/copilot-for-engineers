# Review comments on "Add the volume discount for manifests"

Seven comments, in no particular order. A reviewer can be right, can be
fussy, and can be wrong: a person and a model alike.

**A.** `waybill/discount.py`, line 8: `len(quotes) > 10` gives a manifest of
exactly ten parcels no discount. The spec says ten or more.

**B.** `waybill/discount.py`, line 11: the 5% is taken from each quote's
total, which includes fuel, the remote area fee and insurance. The team's
decision is that discounts apply to base prices only.

**C.** `waybill/discount.py`, line 11: `round(q.total_cents * 0.05)` goes
through a float and rounds half to even, parcel by parcel. Money here is
integer cents, rounded half up, once, on the manifest's sum.

**D.** `waybill/discount.py`, line 8: an empty manifest should raise a
`ValueError`. Returning 0 hides a caller's bug.

**E.** `waybill/discount.py`, line 10: the loop variable `q` would read
better as `quote`.

**F.** `tests/test_discount.py`: nothing tests a manifest of exactly ten
parcels, which is the number the spec names.

**G.** `waybill/discount.py`, line 10: the loop changes the caller's list of
quotes while it adds them up.
