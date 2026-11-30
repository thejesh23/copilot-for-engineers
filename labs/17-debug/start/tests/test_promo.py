from waybill.promo import promo_bands


def test_promo_reduces_one_zone():
    rows = promo_bands("A", 20)
    assert rows[0][1]["A"] == 360
    assert rows[0][1]["B"] == 600
