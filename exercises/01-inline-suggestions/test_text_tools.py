"""Checks for exercise 1. Do not change this file."""

import pytest
from text_tools import initials, slugify, truncate


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Hello, World!", "hello-world"),
        ("  GitHub   Copilot  ", "github-copilot"),
        ("snake_case -- and dashes", "snake-case-and-dashes"),
        ("Version 0.1.0", "version-0-1-0"),
        ("Café Zürich", "cafe-zurich"),
        ("!!!", ""),
        ("", ""),
    ],
)
def test_slugify(text, expected):
    assert slugify(text) == expected


@pytest.mark.parametrize(
    ("text", "limit", "expected"),
    [
        ("Hello world", 8, "Hello w…"),
        ("Hello world", 11, "Hello world"),
        ("Hello world", 7, "Hello…"),
        ("Hello world", 1, "…"),
        ("", 5, ""),
    ],
)
def test_truncate(text, limit, expected):
    assert truncate(text, limit) == expected


@pytest.mark.parametrize("limit", [0, -3])
def test_truncate_rejects_a_limit_below_one(limit):
    with pytest.raises(ValueError):
        truncate("Hello", limit)


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("ada king lovelace", "AKL"),
        ("  Grace   Hopper ", "GH"),
        ("Plato", "P"),
        ("", ""),
    ],
)
def test_initials(name, expected):
    assert initials(name) == expected
