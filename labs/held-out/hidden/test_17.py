from waybill.promo import promo_bands
from waybill.rates import bands, base_price


def test_promo_prices_are_right():
    rows = promo_bands("A", 20)
    assert rows[0][0] == 500
    assert rows[0][1] == {"A": 360, "B": 600, "C": 800}


def test_the_real_prices_are_untouched_afterwards():
    promo_bands("A", 20)
    promo_bands("C", 50)
    assert base_price(400, "A") == 450
    assert base_price(400, "C") == 800
    assert bands()[0][1] == {"A": 450, "B": 600, "C": 800}


def test_calling_it_twice_does_not_compound():
    assert promo_bands("B", 10)[0][1]["B"] == 540
    assert promo_bands("B", 10)[0][1]["B"] == 540
