"""What is added to the base price. Each surcharge is a function in SURCHARGES; a quote applies them in order."""

from collections.abc import Callable
from dataclasses import dataclass

from waybill import config
from waybill.money import percent


@dataclass(frozen=True)
class Context:
    base_cents: int
    remote: bool
    insured_value_cents: int


def _fuel(ctx: Context) -> int:
    return percent(ctx.base_cents, config.FUEL_BASIS_POINTS)


def _remote(ctx: Context) -> int:
    return config.REMOTE_FEE_CENTS if ctx.remote else 0


def _insurance(ctx: Context) -> int:
    if ctx.insured_value_cents <= 0:
        return 0
    return max(percent(ctx.insured_value_cents, config.INSURANCE_BASIS_POINTS), config.INSURANCE_MINIMUM_CENTS)


SURCHARGES: dict[str, Callable[[Context], int]] = {
    "Fuel surcharge": _fuel,
    "Remote area": _remote,
    "Insurance": _insurance,
}
