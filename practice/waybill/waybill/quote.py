"""A quote: the base price for the billable weight, then each surcharge that applies."""

from dataclasses import dataclass, field

from waybill.parcel import Parcel
from waybill.rates import base_price
from waybill.surcharges import SURCHARGES, Context
from waybill.zones import zone_for


@dataclass(frozen=True)
class Line:
    label: str
    cents: int


@dataclass(frozen=True)
class Quote:
    billable_g: int
    zone: str
    lines: tuple[Line, ...] = field(default_factory=tuple)

    @property
    def total_cents(self) -> int:
        return sum(line.cents for line in self.lines)


def quote(parcel: Parcel, postcode: str, insured_value_cents: int = 0, price=base_price) -> Quote:
    """Price a parcel. Each surcharge is worked out on the running total so far."""
    zone = zone_for(postcode)
    base = price(parcel.billable_g, zone.name)
    ctx = Context(base_cents=base, remote=zone.remote, insured_value_cents=insured_value_cents)
    lines = [Line("Base", base)]
    for label, surcharge in SURCHARGES.items():
        cents = surcharge(ctx)
        if cents:
            lines.append(Line(label, cents))
    return Quote(billable_g=parcel.billable_g, zone=zone.name, lines=tuple(lines))
