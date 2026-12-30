"""One solution for exercise 3. The comments name the five bugs."""

import json
import sqlite3
from pathlib import Path


def new_order(customer: str, items: list[str] | None = None) -> dict:
    """Create an order. Every order also gets a printed invoice as its last item."""
    # 1. The default list was created once and shared by every order. Appending also
    #    changed the list that the caller passed in.
    return {
        "customer": customer,
        "items": [*(items or []), "invoice"],
        "cancelled": False,
    }


def total_cents(prices: list[int]) -> int:
    """Add up prices in cents. Orders of 10000 cents or more get 10% off."""
    total = sum(prices)
    # 2. "10000 or more" includes 10000, so this needs >= and not >.
    if total >= 10000:
        total = total * 90 // 100
    return total


def remove_cancelled(orders: list[dict]) -> list[dict]:
    """Remove all cancelled orders from the list and return the list."""
    # 3. Removing items from a list while looping over it skips the next item, so the
    #    second of two cancelled orders in a row stayed in the list.
    orders[:] = [order for order in orders if not order["cancelled"]]
    return orders


def find_orders(connection: sqlite3.Connection, customer: str) -> list[int]:
    """Return the ids of a customer's orders, lowest first."""
    # 4. SQL injection: the name was pasted into the query. Use a parameter.
    query = "SELECT id FROM orders WHERE customer = ? ORDER BY id"
    return [row[0] for row in connection.execute(query, (customer,))]


def load_orders(path: Path) -> list[dict]:
    """Load orders from a JSON file.

    Return an empty list if there is no file yet. Raise ValueError if the file is
    damaged, so that nobody saves an empty list over it.
    """
    # 5. "except Exception" also hid damaged files. json.JSONDecodeError is a
    #    ValueError, so letting it through is enough.
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []
