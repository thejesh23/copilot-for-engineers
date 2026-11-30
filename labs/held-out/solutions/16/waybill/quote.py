"""A quote: the base price for the billable weight, then each surcharge that applies."""

from dataclasses import dataclass, field

from waybill.money import percent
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


EXPRESS_BASIS_POINTS = 15_000  # one and a half times the base price
EXPRESS_MAX_G = 10_000


def _express_base(base: int, billable_g: int, remote: bool) -> int:
    if remote:
        raise ValueError("express is not available for remote areas")
    if billable_g > EXPRESS_MAX_G:
        raise ValueError(f"express is not available over 10 kg: {billable_g} g")
    return percent(base, EXPRESS_BASIS_POINTS)


def quote(
    parcel: Parcel, postcode: str, insured_value_cents: int = 0, price=base_price, service: str = "standard"
) -> Quote:
    """Price a parcel: the base price, then each surcharge, worked out on the base."""
    if service not in ("standard", "express"):
        raise ValueError(f"not a service: {service!r}")
    zone = zone_for(postcode)
    base = price(parcel.billable_g, zone.name)
    label = "Base"
    if service == "express":
        base, label = _express_base(base, parcel.billable_g, zone.remote), "Base (express)"
    ctx = Context(base_cents=base, remote=zone.remote, insured_value_cents=insured_value_cents)
    lines = [Line(label, base)]
    for label, surcharge in SURCHARGES.items():
        cents = surcharge(ctx)
        if cents:
            lines.append(Line(label, cents))
    return Quote(billable_g=parcel.billable_g, zone=zone.name, lines=tuple(lines))
