"""One solution for exercise 2."""

import pytest
from shipping import shipping_cents


@pytest.mark.parametrize(
    ("weight_kg", "expected"),
    [(0.1, 500), (1, 500), (1.01, 800), (5, 800), (5.01, 950), (6, 950), (7.5, 1250)],
)
def test_standard_price(weight_kg, expected):
    assert shipping_cents(weight_kg) == expected


@pytest.mark.parametrize(("weight_kg", "expected"), [(1, 1000), (5, 1600), (6, 1900)])
def test_express_doubles_the_price(weight_kg, expected):
    assert shipping_cents(weight_kg, express=True) == expected


def test_members_get_free_standard_shipping_up_to_5_kg():
    assert shipping_cents(0.5, member=True) == 0
    assert shipping_cents(5, member=True) == 0


def test_members_pay_for_heavy_parcels_and_express():
    assert shipping_cents(6, member=True) == 950
    assert shipping_cents(1, member=True, express=True) == 1000


@pytest.mark.parametrize("weight_kg", [0, -1])
def test_weight_must_be_positive(weight_kg):
    with pytest.raises(ValueError):
        shipping_cents(weight_kg)
