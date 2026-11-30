"""The 2019 flat tariff. Contract customers who never moved to bands are still quoted with it."""

PER_KILO = {"A": 400, "B": 550, "C": 700}
MINIMUM = 450


def base_price(grams: int, zone: str, tariff: str = "v1") -> int:
    kilos = -(-grams // 1000)
    return max(MINIMUM, kilos * PER_KILO[zone])


def fuel_surcharge(base_cents: int) -> int:
    """Ten percent of the base price."""
    return base_cents // 10
