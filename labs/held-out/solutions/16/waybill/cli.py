"""Command line: python -m waybill quote --weight 1200 --to 560034"""

import argparse
import importlib
import sys
from pathlib import Path

from waybill.label import render_summary
from waybill.manifest import read_manifest
from waybill.money import format_cents, parse_cents
from waybill.parcel import Parcel, parse_dims
from waybill.quote import quote
from waybill.rates import base_price
from waybill.weights import format_weight, parse_weight


def pricing(tariff: str):
    """The 2026 bands unless the customer is on an older contract: those live in waybill/legacy/."""
    if tariff == "2026":
        return base_price
    return importlib.import_module(f"waybill.legacy.tariff_{tariff}").base_price


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="waybill", description="Quotes for sending parcels.")
    sub = parser.add_subparsers(dest="command", required=True)
    p_quote = sub.add_parser("quote", help="quote one parcel")
    p_quote.add_argument("--weight", required=True, help="grams")
    p_quote.add_argument("--dims", default="", help="LxWxH in centimetres, for example 30x20x10")
    p_quote.add_argument("--to", required=True, help="destination postcode")
    p_quote.add_argument("--insure", default="", help="declared value, for example 250.00")
    p_quote.add_argument("--tariff", default="2026", choices=["2026", "v1"])
    p_quote.add_argument("--service", default="standard", choices=["standard", "express"])
    p_manifest = sub.add_parser("manifest", help="quote every parcel in a CSV file")
    p_manifest.add_argument("file", type=Path)
    p_manifest.add_argument("--sort", choices=["ref", "total", "weight"])
    p_manifest.add_argument("--detail", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "quote":
            dims = parse_dims(args.dims) if args.dims else (0, 0, 0)
            parcel = Parcel(parse_weight(args.weight), *dims)
            insured = parse_cents(args.insure) if args.insure else 0
            result = quote(parcel, args.to, insured, price=pricing(args.tariff), service=args.service)
            print(f"Zone {result.zone}, billed at {format_weight(result.billable_g)}")
            for line in result.lines:
                print(f"  {line.label:<16}{format_cents(line.cents):>8}")
            print(f"  {'Total':<16}{format_cents(result.total_cents):>8}")
            return 0
        rows, problems = read_manifest(args.file)
        pairs = [(row.ref, row.quote) for row in rows]
        print(render_summary(pairs, {"sort": args.sort, "detail": args.detail}), end="")
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1 if problems else 0
    except ValueError as error:
        print(f"waybill: {error}", file=sys.stderr)
        return 2
