"""The volume discount for manifests."""

from waybill.quote import Quote


def volume_discount(quotes: list[Quote]) -> int:
    """The discount for a manifest, in cents. 0 when there are fewer than ten parcels."""
    if len(quotes) > 10:
        discount = 0
        for q in quotes:
            discount += round(q.total_cents * 0.05)
        return discount
    return 0
