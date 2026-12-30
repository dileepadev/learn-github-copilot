"""One solution for exercise 4.

Usage: python expenses.py FILE [--category NAME] [--by-month]
"""

import argparse
import csv
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path


def parse_amount(text: str, line: int) -> Decimal:
    """Convert an amount, or raise ValueError with the line it is on."""
    try:
        amount = Decimal(text)
    except InvalidOperation:
        amount = Decimal("NaN")
    if not amount.is_finite():
        raise ValueError(f"line {line}: {text!r} is not an amount")
    return amount


def read_expenses(path: str) -> list[dict]:
    """Read a CSV file with the columns date, category and amount."""
    with Path(path).open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        return [
            {
                "date": row["date"],
                "category": row["category"],
                "amount": parse_amount(row["amount"], reader.line_num),
            }
            for row in reader
        ]


def total_of(expenses: list[dict]) -> Decimal:
    return sum((expense["amount"] for expense in expenses), Decimal(0))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Add up expenses from a CSV file.")
    parser.add_argument("file", help="CSV file with date, category and amount columns")
    parser.add_argument("--category", help="only count this category")
    parser.add_argument(
        "--by-month", action="store_true", help="also show a total for each month"
    )
    args = parser.parse_args(argv)

    try:
        expenses = read_expenses(args.file)
    except ValueError as error:
        print(f"{args.file}, {error}", file=sys.stderr)
        return 1

    if args.category is not None:
        wanted = args.category.casefold()
        expenses = [e for e in expenses if e["category"].casefold() == wanted]
    if args.by_month:
        for month in sorted({e["date"][:7] for e in expenses}):
            in_month = [e for e in expenses if e["date"][:7] == month]
            print(f"{month}: {total_of(in_month):.2f}")
    print(f"Total: {total_of(expenses):.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
