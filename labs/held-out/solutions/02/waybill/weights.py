"""Weights are whole grams, as integers, everywhere inside Waybill."""

import re
from decimal import Decimal

MAX_GRAMS = 30_000
_WEIGHT = re.compile(r"(\d+(?:\.\d+)?)\s*(kg|g)?", re.IGNORECASE)


def parse_weight(text: str) -> int:
    """Turn what a person typed into grams: "1500" -> 1500, "1.5kg" -> 1500, "750 g" -> 750."""
    match = _WEIGHT.fullmatch(text.strip())
    if not match:
        raise ValueError(f"not a weight: {text!r}")
    number, unit = Decimal(match.group(1)), (match.group(2) or "g").lower()
    grams = number * 1000 if unit == "kg" else number
    if grams <= 0 or grams != grams.to_integral_value():
        raise ValueError(f"not a weight: {text!r}")
    return int(grams)


def format_weight(grams: int) -> str:
    """1500 -> "1.5 kg", 750 -> "750 g"."""
    if grams < 1000:
        return f"{grams} g"
    kilos = f"{grams / 1000:.3f}".rstrip("0").rstrip(".")
    return f"{kilos} kg"
