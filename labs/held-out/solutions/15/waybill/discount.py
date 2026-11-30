"""The volume discount: 5% off the base prices of a manifest with ten or more parcels."""

from waybill.money import percent
from waybill.quote import Quote

MINIMUM_PARCELS = 10
DISCOUNT_BASIS_POINTS = 500


def volume_discount(quotes: list[Quote]) -> int:
    """The discount for a manifest, in cents. 0 when there are fewer than ten parcels."""
    if len(quotes) < MINIMUM_PARCELS:
        return 0
    base = sum(line.cents for quote in quotes for line in quote.lines if line.label == "Base")
    return percent(base, DISCOUNT_BASIS_POINTS)
