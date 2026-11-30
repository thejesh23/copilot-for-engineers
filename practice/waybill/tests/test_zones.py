import pytest

from waybill.zones import zone_for


def test_longest_prefix_wins():
    assert zone_for("500001").name == "B"
    assert zone_for("560034").name == "A"


def test_remote_areas():
    assert zone_for("791001").remote
    assert not zone_for("700001").remote


@pytest.mark.parametrize("code", ["", "56003", "ABCDEF", "012345"])
def test_bad_postcodes(code):
    with pytest.raises(ValueError):
        zone_for(code)
