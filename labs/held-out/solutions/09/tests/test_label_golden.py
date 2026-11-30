"""What render_summary prints today, pinned before the refactor."""

from waybill.label import render_summary
from waybill.parcel import Parcel
from waybill.quote import quote

ROWS = [
    ("ORD-2", quote(Parcel(400), "110001")),
    ("ORD-1", quote(Parcel(1800), "560034", 25_000)),
    ("ORD-3", quote(Parcel(5200), "791001", 120_000)),
]


def test_plain():
    expected = (
        "MANIFEST SUMMARY\n"
        "========================================\n"
        "ORD-2 (A, 400 g)                   $5.06\n"
        "ORD-1 (A, 1.8 kg)                 $10.38\n"
        "ORD-3 (C, 5.2 kg)                 $57.13\n"
        "----------------------------------------\n"
        "TOTAL 3 parcels, 7.4 kg           $72.57\n"
    )
    assert render_summary(ROWS, None) == expected


def test_detail_sorted():
    expected = (
        "MANIFEST SUMMARY\n"
        "================================================\n"
        "ORD-3 (C, 5.2 kg)                         €57.13\n"
        "  + Fuel surcharge                         €4.63\n"
        "  + Remote area                            €3.50\n"
        "  + Insurance                             €12.00\n"
        "ORD-1 (A, 1.8 kg)                         €10.38\n"
        "  + Fuel surcharge                         €0.88\n"
        "  + Insurance                              €2.50\n"
        "ORD-2 (A, 400 g)                           €5.06\n"
        "  + Fuel surcharge                         €0.56\n"
        "------------------------------------------------\n"
        "TOTAL 3 parcels, 7.4 kg                   €72.57\n"
    )
    assert render_summary(ROWS, {"sort": "total", "detail": True, "currency": "€", "width": 48}) == expected


def test_limited():
    expected = (
        "MANIFEST SUMMARY\n"
        "========================================\n"
        "ORD-1 (A, 1.8 kg)                 $10.38\n"
        "... and 2 more parcels\n"
        "----------------------------------------\n"
        "TOTAL 3 parcels, 7.4 kg           $72.57\n"
    )
    assert render_summary(ROWS, {"limit": 1, "sort": "ref"}) == expected


def test_empty_manifest():
    assert render_summary([]).splitlines()[-1] == "TOTAL 0 parcels" + " " * 20 + "$0.00"
