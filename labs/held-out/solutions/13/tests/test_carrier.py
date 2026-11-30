from waybill.parcel import carrier_billable_g


def test_rounds_up_to_the_next_half_kilogram():
    assert carrier_billable_g(501) == 1000
