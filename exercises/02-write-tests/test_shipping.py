"""Exercise 2: add your tests here."""

from shipping import shipping_cents


def test_light_parcel():
    assert shipping_cents(0.5) == 500
