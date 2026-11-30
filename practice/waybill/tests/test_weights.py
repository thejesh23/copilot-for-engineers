import pytest

from waybill.weights import format_weight, parse_weight


def test_parse_weight_reads_grams():
    assert parse_weight("1500") == 1500
    assert parse_weight(" 250 ") == 250


@pytest.mark.parametrize("text", ["", "abc", "-5", "0", "1.5"])
def test_parse_weight_rejects(text):
    with pytest.raises(ValueError):
        parse_weight(text)


def test_format_weight():
    assert format_weight(750) == "750 g"
    assert format_weight(1500) == "1.5 kg"
    assert format_weight(2000) == "2 kg"
