from waybill.label import render_summary
from waybill.parcel import Parcel
from waybill.quote import quote

ROWS = [("ORD-2", quote(Parcel(400), "110001")), ("ORD-1", quote(Parcel(1800), "560034", 25_000))]


def test_summary_has_a_line_per_parcel_and_a_total():
    text = render_summary(ROWS)
    assert text.splitlines()[0] == "MANIFEST SUMMARY"
    assert "ORD-2 (A, 400 g)" in text
    assert text.splitlines()[-1].startswith("TOTAL 2 parcels, 2.2 kg")
    assert text.splitlines()[-1].endswith("$15.44")


def test_summary_sorts_by_ref():
    lines = render_summary(ROWS, {"sort": "ref"}).splitlines()
    assert lines[2].startswith("ORD-1") and lines[3].startswith("ORD-2")
