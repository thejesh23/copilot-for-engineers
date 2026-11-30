"""Money is whole cents, as integers. Floats never hold an amount."""


def format_cents(cents: int) -> str:
    """1250 -> "12.50", -5 -> "-0.05"."""
    sign = "-" if cents < 0 else ""
    whole, part = divmod(abs(cents), 100)
    return f"{sign}{whole}.{part:02d}"


def parse_cents(text: str) -> int:
    """ "12.50" -> 1250. At most two decimals."""
    cleaned = text.strip()
    sign = -1 if cleaned.startswith("-") else 1
    whole, _, part = cleaned.lstrip("-").partition(".")
    if not whole.isdigit() or (part and not part.isdigit()) or len(part) > 2:
        raise ValueError(f"not an amount: {text!r}")
    return sign * (int(whole) * 100 + int(part.ljust(2, "0") or 0))


def percent(cents: int, basis_points: int) -> int:
    """A share of an amount, rounded half up. 1250 basis points is 12.5 percent."""
    return (cents * basis_points + 5_000) // 10_000
