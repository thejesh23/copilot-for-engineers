import pytest

from waybill.rates import bands, base_price


@pytest.mark.parametrize(("limit", "prices"), bands())
def test_a_parcel_at_the_top_of_a_band_pays_that_band(limit, prices):
    assert base_price(limit, "A") == prices["A"]
