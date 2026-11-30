"""A parcel, and the weight it is billed at."""

from dataclasses import dataclass

from waybill import config


@dataclass(frozen=True)
class Parcel:
    weight_g: int
    length_cm: int = 0
    width_cm: int = 0
    height_cm: int = 0

    @property
    def volumetric_g(self) -> int:
        """Big, light parcels are billed by size: cubic centimetres over the divisor, in kilograms."""
        volume = self.length_cm * self.width_cm * self.height_cm
        return volume * 1000 // config.volumetric_divisor()

    @property
    def billable_g(self) -> int:
        return max(self.weight_g, self.volumetric_g)


def parse_dims(text: str) -> tuple[int, int, int]:
    """ "30x20x10" -> (30, 20, 10), in centimetres."""
    parts = text.lower().split("x")
    if len(parts) != 3 or not all(part.strip().isdigit() for part in parts):
        raise ValueError(f"not dimensions: {text!r}")
    return tuple(int(part) for part in parts)


CARRIER_STEP_G = 500
CARRIER_MAX_G = 30_000


def carrier_billable_g(grams: int) -> int:
    """The weight the carrier bills: rounded up to the next 500 g. Over 30 kg they do not carry."""
    if grams <= 0:
        raise ValueError(f"not a weight: {grams!r}")
    if grams > CARRIER_MAX_G:
        raise ValueError(f"too heavy for the carrier: {grams} g")
    return -(-grams // CARRIER_STEP_G) * CARRIER_STEP_G
