import pytest

from waybill.parcel import carrier_billable_g


@pytest.mark.parametrize(
    ("grams", "billed"),
    [(1, 500), (499, 500), (500, 500), (501, 1000), (1000, 1000), (1001, 1500), (29_501, 30_000), (30_000, 30_000)],
)
def test_rounds_up_in_half_kilogram_steps(grams, billed):
    assert carrier_billable_g(grams) == billed


@pytest.mark.parametrize("grams", [0, -1, 30_001, 45_000])
def test_rejects_what_the_carrier_rejects(grams):
    with pytest.raises(ValueError):
        carrier_billable_g(grams)
