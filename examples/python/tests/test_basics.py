"""Tests for examples/python/basics.py"""

import math

import pytest
from basics import (
    celsius_to_fahrenheit,
    factorial,
    flatten,
    is_palindrome,
    most_frequent,
)


@pytest.mark.parametrize(("n", "expected"), [(0, 1), (1, 1), (5, 120), (6, 720)])
def test_factorial(n, expected):
    assert factorial(n) == expected


def test_factorial_large_number():
    assert factorial(5000) == math.factorial(5000)


def test_factorial_negative_raises():
    with pytest.raises(ValueError, match="non-negative"):
        factorial(-1)


@pytest.mark.parametrize(
    "text", ["racecar", "Racecar", "race car", "A man a plan a canal Panama", ""]
)
def test_is_palindrome_true(text):
    assert is_palindrome(text) is True


@pytest.mark.parametrize("text", ["hello", "Madam, I'm Adam"])
def test_is_palindrome_false(text):
    assert is_palindrome(text) is False


def test_most_frequent_basic():
    assert most_frequent([1, 2, 2, 3, 3, 3]) == 3


def test_most_frequent_single():
    assert most_frequent([42]) == 42


def test_most_frequent_empty():
    assert most_frequent([]) is None


def test_most_frequent_tie_returns_first():
    # Many different strings, so that a version that depends on the order of a set
    # is very unlikely to pass by luck.
    words = [f"word-{number}" for number in range(100)]
    assert most_frequent(words) == "word-0"
    assert most_frequent(reversed(words)) == "word-99"


@pytest.mark.parametrize(("celsius", "expected"), [(0, 32), (100, 212), (-40, -40)])
def test_celsius_to_fahrenheit(celsius, expected):
    assert celsius_to_fahrenheit(celsius) == expected


def test_celsius_to_fahrenheit_body_temperature():
    assert celsius_to_fahrenheit(37) == pytest.approx(98.6)


def test_flatten_nested():
    assert flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]


def test_flatten_already_flat():
    assert flatten([1, 2, 3]) == [1, 2, 3]


def test_flatten_empty():
    assert flatten([]) == []
    assert flatten([[], [[]]]) == []


def test_flatten_does_not_change_its_input():
    nested = [1, [2, 3]]
    flatten(nested)
    assert nested == [1, [2, 3]]
