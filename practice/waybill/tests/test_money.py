import pytest

from waybill.money import format_cents, parse_cents, percent


def test_format_cents():
    assert format_cents(1250) == "12.50"
    assert format_cents(5) == "0.05"
    assert format_cents(-5) == "-0.05"


def test_parse_cents():
    assert parse_cents("12.50") == 1250
    assert parse_cents("12.5") == 1250
    assert parse_cents("12") == 1200


@pytest.mark.parametrize("text", ["", "abc", "1.234", "1,00"])
def test_parse_cents_rejects(text):
    with pytest.raises(ValueError):
        parse_cents(text)


def test_percent_rounds_half_up():
    assert percent(700, 1250) == 88  # 87.5
    assert percent(450, 1250) == 56  # 56.25
