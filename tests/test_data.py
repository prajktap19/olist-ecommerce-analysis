import sqlite3
from pathlib import Path

import pytest

DB = Path(__file__).resolve().parents[1] / "data" / "olist.db"


@pytest.mark.parametrize("sql", [
    "SELECT COUNT(*) - COUNT(DISTINCT order_id) FROM orders",
    "SELECT COUNT(*) - COUNT(DISTINCT order_id) FROM delivered",
    "SELECT COUNT(*) FROM delivered WHERE revenue <= 0",
    "SELECT COUNT(*) FROM delivered WHERE delivery_days < 0",
    "SELECT COUNT(*) FROM delivered WHERE score NOT BETWEEN 1 AND 5",
    "SELECT COUNT(*) FROM items LEFT JOIN orders USING (order_id) WHERE orders.order_id IS NULL",
])
def test_no_bad_rows(sql):
    with sqlite3.connect(DB) as con:
        assert con.execute(sql).fetchone()[0] == 0
