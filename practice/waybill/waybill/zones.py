"""Which zone a postcode is in. The longest matching prefix in data/zones.csv wins."""

import csv
from dataclasses import dataclass
from functools import cache
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


@dataclass(frozen=True)
class Zone:
    name: str
    remote: bool


@cache
def _table() -> dict[str, Zone]:
    with (DATA / "zones.csv").open(encoding="utf-8", newline="") as handle:
        return {row["prefix"]: Zone(row["zone"], row["remote"] == "1") for row in csv.DictReader(handle)}


def zone_for(postcode: str) -> Zone:
    code = postcode.strip().replace(" ", "")
    if not code.isdigit() or len(code) != 6:
        raise ValueError(f"not a postcode: {postcode!r}")
    for length in range(len(code), 0, -1):
        zone = _table().get(code[:length])
        if zone:
            return zone
    raise ValueError(f"no zone for postcode {postcode!r}")
