from waybill.parcel import Parcel
from waybill.quote import quote


def labels(result):
    return [line.label for line in result.lines]


def test_plain_quote_is_base_plus_fuel():
    result = quote(Parcel(400), "110001")
    assert labels(result) == ["Base", "Fuel surcharge"]
    assert result.total_cents == 450 + 56


def test_remote_area_adds_a_flat_fee():
    result = quote(Parcel(400), "791001")
    assert labels(result) == ["Base", "Fuel surcharge", "Remote area"]
    assert result.total_cents == 800 + 100 + 350


def test_insurance_is_one_percent_with_a_minimum():
    assert quote(Parcel(400), "110001", insured_value_cents=25_000).lines[-1].cents == 250
    assert quote(Parcel(400), "110001", insured_value_cents=2_000).lines[-1].cents == 100


def test_quote_uses_billable_weight():
    assert quote(Parcel(900, 60, 40, 40), "400001").billable_g == 19200
