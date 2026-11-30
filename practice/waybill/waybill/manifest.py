"""A manifest is a CSV of parcels to quote in one go: ref,weight,dims,postcode,insured."""

import csv
from dataclasses import dataclass
from pathlib import Path

from waybill.money import parse_cents
from waybill.parcel import Parcel, parse_dims
from waybill.quote import Quote, quote
from waybill.weights import parse_weight


@dataclass(frozen=True)
class Row:
    ref: str
    quote: Quote


def read_manifest(path: Path) -> tuple[list[Row], list[str]]:
    """Quote every row. Returns the quoted rows, and one message per row that could not be quoted."""
    rows: list[Row] = []
    problems: list[str] = []
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for record in reader:
            number = reader.line_num
            if not any((value or "").strip() for value in record.values()):
                continue
            try:
                dims = parse_dims(record["dims"]) if record.get("dims") else (0, 0, 0)
                parcel = Parcel(parse_weight(record["weight"]), *dims)
                insured = parse_cents(record["insured"]) if record.get("insured") else 0
                rows.append(Row(record["ref"].strip(), quote(parcel, record["postcode"], insured)))
            except (ValueError, KeyError) as error:
                problems.append(f"line {number}: {error}")
    return rows, problems
