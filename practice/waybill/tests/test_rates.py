import pytest

from waybill.rates import bands, base_price


def test_bands_are_sorted_lightest_first():
    limits = [limit for limit, _ in bands()]
    assert limits == sorted(limits)
    assert limits[0] == 500


def test_base_price_by_band_and_zone():
    assert base_price(400, "A") == 450
    assert base_price(1800, "B") == 950
    assert base_price(12000, "C") == 6100


def test_too_heavy():
    with pytest.raises(ValueError):
        base_price(30001, "A")
