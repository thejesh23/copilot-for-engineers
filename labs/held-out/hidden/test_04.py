from waybill.discount import volume_discount
from waybill.parcel import Parcel
from waybill.quote import quote


def many(count, grams, postcode, insured=0):
    return [quote(Parcel(grams), postcode, insured) for _ in range(count)]


def test_nine_parcels_get_nothing():
    assert volume_discount(many(9, 400, "110001")) == 0


def test_five_percent_of_the_base_prices():
    assert volume_discount(many(10, 400, "110001")) == 225  # ten bases of 4.50


def test_surcharges_are_not_discounted():
    # base 8.00 each; fuel, the remote fee and insurance must not count
    assert volume_discount(many(10, 400, "791001", insured=50_000)) == 400


def test_rounded_once_on_the_whole_manifest_half_up():
    assert volume_discount(many(11, 900, "110001")) == 303  # 5% of 60.50 is 3.025


def test_not_rounded_parcel_by_parcel():
    quotes = many(3, 400, "110001") + many(7, 900, "110001")  # bases 13.50 + 38.50
    assert volume_discount(quotes) == 260
