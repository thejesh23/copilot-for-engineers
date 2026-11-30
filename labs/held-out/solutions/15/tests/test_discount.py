from waybill.discount import volume_discount
from waybill.parcel import Parcel
from waybill.quote import quote


def test_small_manifests_get_no_discount():
    assert volume_discount([quote(Parcel(400), "110001")] * 9) == 0


def test_exactly_ten_parcels_get_the_discount():
    assert volume_discount([quote(Parcel(400), "110001")] * 10) == 225


def test_surcharges_are_not_discounted():
    assert volume_discount([quote(Parcel(400), "791001", 50_000)] * 10) == 400


def test_rounded_once_half_up():
    assert volume_discount([quote(Parcel(900), "110001")] * 11) == 303


def test_empty_manifest():
    assert volume_discount([]) == 0
