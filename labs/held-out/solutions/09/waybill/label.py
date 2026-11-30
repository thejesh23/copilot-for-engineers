"""The manifest summary that the depot prints."""

from waybill.money import format_cents
from waybill.weights import format_weight

DEFAULT_WIDTH = 40
SORT_KEYS = {
    "total": lambda row: (-row[1].total_cents, row[0]),
    "ref": lambda row: row[0],
    "weight": lambda row: (row[1].billable_g, row[0]),
}


def render_summary(rows, opts=None):
    """rows: list of (ref, quote). opts: dict with any of sort, currency, width, detail, limit."""
    opts = opts or {}
    width = _width(opts.get("width"))
    currency = opts.get("currency") or "$"
    ordered = _ordered(list(rows), opts.get("sort"))
    shown = _shown(ordered, opts.get("limit"))
    lines = ["MANIFEST SUMMARY", "=" * width]
    for ref, quote in shown:
        lines.append(_parcel_line(ref, quote, width, currency))
        if opts.get("detail"):
            lines += _detail_lines(quote, width, currency)
    lines += _hidden_line(len(ordered) - len(shown))
    lines.append("-" * width)
    lines.append(_total_line(ordered, width, currency))
    return "\n".join(lines) + "\n"


def _width(asked):
    return asked if asked is not None and asked > DEFAULT_WIDTH else DEFAULT_WIDTH


def _ordered(rows, sort):
    key = SORT_KEYS.get(sort)
    return sorted(rows, key=key) if key else rows


def _shown(rows, limit):
    return rows[:limit] if limit is not None and limit >= 0 else rows


def _columns(left, amount, width):
    return left + " " * (width - len(left) - len(amount)) + amount


def _parcel_line(ref, quote, width, currency):
    amount = currency + format_cents(quote.total_cents)
    left = f"{ref} ({quote.zone}, {format_weight(quote.billable_g)})"
    if len(left) > width - len(amount) - 1:
        left = left[: width - len(amount) - 4] + "..."
    return _columns(left, amount, width)


def _detail_lines(quote, width, currency):
    extras = [line for line in quote.lines if line.label != "Base"]
    return [_columns("  + " + line.label, currency + format_cents(line.cents), width) for line in extras]


def _hidden_line(hidden):
    if hidden <= 0:
        return []
    return [f"... and {hidden} more parcel{'' if hidden == 1 else 's'}"]


def _total_line(rows, width, currency):
    weight = sum(quote.billable_g for _, quote in rows)
    label = "TOTAL 0 parcels"
    if weight > 0:
        label = f"TOTAL {len(rows)} parcel{'' if len(rows) == 1 else 's'}, {format_weight(weight)}"
    return _columns(label, currency + format_cents(sum(quote.total_cents for _, quote in rows)), width)
