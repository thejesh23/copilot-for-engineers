# Volume discount

**Status:** agreed, not built

A manifest with ten or more parcels gets 5% off.

## Interface

`waybill/discount.py`:

```python
def volume_discount(quotes: list[Quote]) -> int:
    """The discount for a manifest, in cents. 0 when there are fewer than ten parcels."""
```

The manifest summary will show it as its own line later. That is a separate
change.

## Out of scope

- Contract customers on the old tariff
- Discounts that depend on weight
