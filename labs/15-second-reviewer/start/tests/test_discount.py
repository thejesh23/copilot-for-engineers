from waybill.discount import volume_discount
from waybill.parcel import Parcel
from waybill.quote import quote


def test_small_manifests_get_no_discount():
    assert volume_discount([quote(Parcel(400), "110001")] * 9) == 0


def test_large_manifests_get_a_discount():
    assert volume_discount([quote(Parcel(400), "110001")] * 11) > 0


def test_empty_manifest():
    assert volume_discount([]) == 0
