"""Campaign prices: one zone's base prices reduced by a percentage, for the campaign page."""

from waybill.rates import bands


def promo_bands(zone: str, percent_off: int, tariff: str = "2026"):
    """The tariff's bands with one zone's prices reduced. The page shows them next to the usual prices.

    Returns new rows. bands() hands every caller the same cached rows, so they must not be changed.
    """
    return tuple(
        (limit, {**prices, zone: prices[zone] * (100 - percent_off) // 100}) for limit, prices in bands(tariff)
    )
