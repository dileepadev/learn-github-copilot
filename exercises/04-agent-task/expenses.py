"""Exercise 4: a small command-line tool for Copilot to extend.

Usage: python expenses.py FILE
"""

import argparse
import csv
from decimal import Decimal
from pathlib import Path


def read_expenses(path: str) -> list[dict]:
    """Read a CSV file with the columns date, category and amount."""
    with Path(path).open(encoding="utf-8", newline="") as file:
        return [
            {
                "date": row["date"],
                "category": row["category"],
                "amount": Decimal(row["amount"]),
            }
            for row in csv.DictReader(file)
        ]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Add up expenses from a CSV file.")
    parser.add_argument("file", help="CSV file with date, category and amount columns")
    args = parser.parse_args(argv)

    expenses = read_expenses(args.file)
    total = sum((expense["amount"] for expense in expenses), Decimal(0))
    print(f"Total: {total:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
