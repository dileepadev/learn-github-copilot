"""Exercise 2: this code is correct. Your job is to write its tests."""

import math


def shipping_cents(
    weight_kg: float, *, express: bool = False, member: bool = False
) -> int:
    """Return the shipping cost of a parcel in cents.

    - Up to and including 1 kg costs 500.
    - Up to and including 5 kg costs 800.
    - Over 5 kg costs 800, plus 150 for each extra kilogram or part of one.
    - Express doubles the cost.
    - Members pay nothing for standard shipping up to and including 5 kg. They pay
      the normal price for heavier parcels and for express.

    Raise ValueError if the weight is zero or less.
    """
    if weight_kg <= 0:
        raise ValueError("weight_kg must be more than 0")
    if member and not express and weight_kg <= 5:
        return 0
    if weight_kg <= 1:
        cost = 500
    elif weight_kg <= 5:
        cost = 800
    else:
        cost = 800 + 150 * math.ceil(weight_kg - 5)
    return cost * 2 if express else cost
