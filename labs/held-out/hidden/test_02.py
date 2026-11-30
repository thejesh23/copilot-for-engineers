import pytest

from waybill.weights import parse_weight


@pytest.mark.parametrize(
    ("text", "grams"),
    [
        ("1.5kg", 1500),
        ("2kg", 2000),
        ("750g", 750),
        ("0.25 kg", 250),
        ("12 KG", 12000),
        ("1500", 1500),
        (" 3kg ", 3000),
    ],
)
def test_weights_with_units(text, grams):
    assert parse_weight(text) == grams


@pytest.mark.parametrize("text", ["", "kg", "abc", "-1kg", "1.5.2kg", "1,5kg", "12lb", "0", "0kg", "1.5", "kg5"])
def test_still_rejects(text):
    with pytest.raises(ValueError):
        parse_weight(text)
