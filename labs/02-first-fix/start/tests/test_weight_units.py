from waybill.weights import parse_weight


def test_parse_weight_accepts_kilograms():
    assert parse_weight("1.5kg") == 1500
