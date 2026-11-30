"""Settings that operations can change without a release."""

import os

VOLUMETRIC_DIVISOR = 5000  # cubic centimetres per kilogram
FUEL_BASIS_POINTS = 1250  # 12.5 percent of the base price
REMOTE_FEE_CENTS = 350
INSURANCE_BASIS_POINTS = 100  # 1 percent of the declared value
INSURANCE_MINIMUM_CENTS = 100


def volumetric_divisor() -> int:
    """Air freight contracts use 6000. Operations set WAYBILL_DIVISOR on those depots."""
    return int(os.environ.get("WAYBILL_DIVISOR", VOLUMETRIC_DIVISOR))
