"""Checks for exercise 4. Do not change this file."""

from pathlib import Path

import pytest
from expenses import main

SAMPLE = str(Path(__file__).with_name("expenses.csv"))


@pytest.fixture
def csv_file(tmp_path):
    def write(*rows: str) -> str:
        path = tmp_path / "expenses.csv"
        lines = ["date,category,amount", *rows]
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return str(path)

    return write


# These pass before you start, and must still pass at the end.


def test_total(capsys):
    assert main([SAMPLE]) == 0
    assert capsys.readouterr().out == "Total: 180.50\n"


def test_total_of_an_empty_file(csv_file, capsys):
    assert main([csv_file()]) == 0
    assert capsys.readouterr().out == "Total: 0.00\n"


# These describe the new features.


def test_category(capsys):
    assert main([SAMPLE, "--category", "food"]) == 0
    assert capsys.readouterr().out == "Total: 86.30\n"


def test_category_ignores_case(capsys):
    assert main([SAMPLE, "--category", "Food"]) == 0
    assert capsys.readouterr().out == "Total: 86.30\n"


def test_category_without_matches(capsys):
    assert main([SAMPLE, "--category", "rent"]) == 0
    assert capsys.readouterr().out == "Total: 0.00\n"


def test_by_month(capsys):
    assert main([SAMPLE, "--by-month"]) == 0
    assert capsys.readouterr().out.splitlines() == [
        "2026-10: 60.50",
        "2026-11: 40.95",
        "2026-12: 79.05",
        "Total: 180.50",
    ]


def test_by_month_sorts_the_months(csv_file, capsys):
    path = csv_file("2027-01-05,food,1.00", "2026-12-05,food,2.00")
    assert main([path, "--by-month"]) == 0
    assert capsys.readouterr().out.splitlines() == [
        "2026-12: 2.00",
        "2027-01: 1.00",
        "Total: 3.00",
    ]


def test_category_and_by_month_together(capsys):
    assert main([SAMPLE, "--category", "travel", "--by-month"]) == 0
    assert capsys.readouterr().out.splitlines() == [
        "2026-10: 48.00",
        "2026-12: 15.00",
        "Total: 63.00",
    ]


@pytest.mark.parametrize("amount", ["abc", "", "NaN"])
def test_bad_amount_names_the_line(csv_file, capsys, amount):
    path = csv_file("2026-10-03,food,12.50", f"2026-10-04,food,{amount}")
    assert main([path]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "line 3" in captured.err
