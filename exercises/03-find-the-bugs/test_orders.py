"""Checks for exercise 3.

STOP: these tests show where the bugs are. Write down what your review found first.
"""

import json
import sqlite3

import pytest
from orders import (
    find_orders,
    load_orders,
    new_order,
    remove_cancelled,
    total_cents,
)


def test_new_orders_do_not_share_items():
    assert new_order("Ada")["items"] == ["invoice"]
    assert new_order("Grace")["items"] == ["invoice"]


def test_new_order_does_not_change_the_callers_list():
    items = ["book"]
    assert new_order("Ada", items)["items"] == ["book", "invoice"]
    assert items == ["book"]


@pytest.mark.parametrize(
    ("prices", "expected"),
    [([], 0), ([9999], 9999), ([4000, 6000], 9000), ([20000], 18000)],
)
def test_total(prices, expected):
    assert total_cents(prices) == expected


def test_remove_cancelled_removes_neighbours():
    orders = [{"id": n, "cancelled": n in (2, 3)} for n in range(1, 5)]
    assert [order["id"] for order in remove_cancelled(orders)] == [1, 4]
    assert [order["id"] for order in orders] == [1, 4]


@pytest.fixture
def connection():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE orders (id INTEGER, customer TEXT)")
    rows = [(3, "Ada"), (1, "Ada"), (2, "O'Brien")]
    connection.executemany("INSERT INTO orders VALUES (?, ?)", rows)
    yield connection
    connection.close()


def test_find_orders(connection):
    assert find_orders(connection, "Ada") == [1, 3]
    assert find_orders(connection, "O'Brien") == [2]


def test_find_orders_treats_the_name_as_data(connection):
    assert find_orders(connection, "' OR '1'='1") == []


def test_load_orders(tmp_path):
    path = tmp_path / "orders.json"
    assert load_orders(path) == []
    path.write_text(json.dumps([{"id": 1}]), encoding="utf-8")
    assert load_orders(path) == [{"id": 1}]


def test_load_orders_reports_a_damaged_file(tmp_path):
    path = tmp_path / "orders.json"
    path.write_text('[{"id": 1}', encoding="utf-8")
    with pytest.raises(ValueError):
        load_orders(path)
