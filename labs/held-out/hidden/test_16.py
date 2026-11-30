import pytest

from waybill.cli import main
from waybill.parcel import Parcel
from waybill.quote import quote


def lines(result):
    return [(line.label, line.cents) for line in result.lines]


def test_express_is_one_and_a_half_times_the_base_with_fuel_on_the_new_base():
    assert lines(quote(Parcel(400), "110001", service="express")) == [("Base (express)", 675), ("Fuel surcharge", 84)]


def test_insurance_does_not_change():
    result = quote(Parcel(900), "400001", insured_value_cents=25_000, service="express")
    assert lines(result) == [("Base (express)", 1125), ("Fuel surcharge", 141), ("Insurance", 250)]


def test_standard_is_unchanged_and_is_the_default():
    assert lines(quote(Parcel(400), "110001")) == [("Base", 450), ("Fuel surcharge", 56)]
    assert quote(Parcel(400), "110001", service="standard") == quote(Parcel(400), "110001")


def test_not_available_to_remote_areas():
    with pytest.raises(ValueError):
        quote(Parcel(400), "791001", service="express")


def test_ten_kilograms_is_allowed_and_more_is_not():
    assert quote(Parcel(9_999), "110001", service="express").lines[0].cents == 2550
    assert quote(Parcel(10_000), "110001", service="express").lines[0].label == "Base (express)"
    with pytest.raises(ValueError):
        quote(Parcel(10_001), "110001", service="express")


def test_the_limit_is_on_billable_weight():
    with pytest.raises(ValueError):
        quote(Parcel(900, 60, 40, 40), "110001", service="express")  # billed at 19.2 kg


def test_unknown_service_is_an_error():
    with pytest.raises(ValueError):
        quote(Parcel(400), "110001", service="overnight")


def test_command_line(capsys):
    assert main(["quote", "--weight", "400", "--to", "110001", "--service", "express"]) == 0
    out = capsys.readouterr().out
    assert "Base (express)" in out
    assert out.splitlines()[-1].split() == ["Total", "7.59"]


def test_command_line_refusal_is_an_error_message(capsys):
    assert main(["quote", "--weight", "400", "--to", "791001", "--service", "express"]) == 2
    assert "remote" in capsys.readouterr().err.lower()
