"""Weights are whole grams, as integers, everywhere inside Waybill."""

MAX_GRAMS = 30_000


def parse_weight(text: str) -> int:
    """Turn what a person typed into grams: "1500" -> 1500."""
    cleaned = text.strip()
    if not cleaned.isdigit():
        raise ValueError(f"not a weight: {text!r}")
    grams = int(cleaned)
    if grams <= 0:
        raise ValueError(f"not a weight: {text!r}")
    return grams


def format_weight(grams: int) -> str:
    """1500 -> "1.5 kg", 750 -> "750 g"."""
    if grams < 1000:
        return f"{grams} g"
    kilos = f"{grams / 1000:.3f}".rstrip("0").rstrip(".")
    return f"{kilos} kg"
