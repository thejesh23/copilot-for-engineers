import pytest

from waybill.rates import base_price

EDGES = [(500, 450), (1000, 550), (2000, 700), (5000, 1100), (10000, 1700), (20000, 2800), (30000, 3900)]


@pytest.mark.parametrize(("grams", "cents"), EDGES)
def test_the_top_of_each_band_pays_that_band(grams, cents):
    assert base_price(grams, "A") == cents


@pytest.mark.parametrize(
    ("grams", "cents"), [(1, 450), (499, 450), (501, 550), (1999, 700), (2001, 1100), (29999, 3900)]
)
def test_either_side_of_an_edge(grams, cents):
    assert base_price(grams, "A") == cents


def test_other_zones_follow_the_same_bands():
    assert base_price(2000, "B") == 950
    assert base_price(2000, "C") == 1400


def test_over_the_heaviest_band_is_still_too_heavy():
    with pytest.raises(ValueError):
        base_price(30001, "A")
