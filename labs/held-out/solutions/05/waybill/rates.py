"""Base prices by weight band and zone, from the signed-off tariff in data/tariffs/."""

import csv
from functools import cache
from pathlib import Path

TARIFFS = Path(__file__).resolve().parent.parent / "data" / "tariffs"


@cache
def bands(tariff: str = "2026") -> tuple[tuple[int, dict[str, int]], ...]:
    """Rows of (heaviest weight in the band, price in cents by zone), lightest band first."""
    with (TARIFFS / f"{tariff}.csv").open(encoding="utf-8", newline="") as handle:
        rows = [
            (int(row.pop("max_grams")), {zone: int(price) for zone, price in row.items()})
            for row in csv.DictReader(handle)
        ]
    return tuple(sorted(rows))


def base_price(grams: int, zone: str, tariff: str = "2026") -> int:
    """The price of the lightest band that the parcel fits in."""
    for max_grams, prices in bands(tariff):
        if grams <= max_grams:
            return prices[zone]
    raise ValueError(f"too heavy: {grams} g")
