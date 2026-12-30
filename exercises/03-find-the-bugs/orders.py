"""Exercise 3: this code runs, but it has five bugs. Find them with a review."""

import json
import sqlite3
from pathlib import Path


def new_order(customer: str, items: list[str] = []) -> dict:
    """Create an order. Every order also gets a printed invoice as its last item."""
    items.append("invoice")
    return {"customer": customer, "items": items, "cancelled": False}


def total_cents(prices: list[int]) -> int:
    """Add up prices in cents. Orders of 10000 cents or more get 10% off."""
    total = sum(prices)
    if total > 10000:
        total = total * 90 // 100
    return total


def remove_cancelled(orders: list[dict]) -> list[dict]:
    """Remove all cancelled orders from the list and return the list."""
    for order in orders:
        if order["cancelled"]:
            orders.remove(order)
    return orders


def find_orders(connection: sqlite3.Connection, customer: str) -> list[int]:
    """Return the ids of a customer's orders, lowest first."""
    query = f"SELECT id FROM orders WHERE customer = '{customer}' ORDER BY id"
    return [row[0] for row in connection.execute(query)]


def load_orders(path: Path) -> list[dict]:
    """Load orders from a JSON file.

    Return an empty list if there is no file yet. Raise ValueError if the file is
    damaged, so that nobody saves an empty list over it.
    """
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []
