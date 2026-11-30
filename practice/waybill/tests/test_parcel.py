import pytest

from waybill.parcel import Parcel, parse_dims


def test_billable_weight_is_the_larger_of_actual_and_volumetric():
    assert Parcel(900, 60, 40, 40).billable_g == 19200
    assert Parcel(1800, 30, 20, 10).billable_g == 1800


def test_no_dimensions_means_actual_weight():
    assert Parcel(400).billable_g == 400


def test_parse_dims():
    assert parse_dims("30x20x10") == (30, 20, 10)
    assert parse_dims("30X20X10") == (30, 20, 10)


@pytest.mark.parametrize("text", ["", "30x20", "axbxc", "30x20x10x5"])
def test_parse_dims_rejects(text):
    with pytest.raises(ValueError):
        parse_dims(text)
