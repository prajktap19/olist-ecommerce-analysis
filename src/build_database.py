"""Download Olist's public data (once) and load it into SQLite."""
import sqlite3
import subprocess
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "source"
DB = ROOT / "data" / "olist.db"
REPO = "https://github.com/olist/work-at-olist-data.git"
TABLES = {"orders": "olist_orders_dataset", "items": "olist_order_items_dataset",
          "customers": "olist_customers_dataset", "reviews": "olist_order_reviews_dataset",
          "products": "olist_products_dataset", "translation": "product_category_name_translation"}


def main():
    if not SOURCE.exists():
        subprocess.run(["git", "clone", "--depth", "1", REPO, str(SOURCE)], check=True)
    DB.unlink(missing_ok=True)
    with sqlite3.connect(DB) as con:
        for table, file in TABLES.items():
            df = pd.read_csv(SOURCE / "datasets" / f"{file}.csv", encoding="utf-8-sig")
            df.to_sql(table, con, index=False)
            print(f"{table}: {len(df):,} rows")
        con.executescript((ROOT / "sql" / "00_views.sql").read_text())


if __name__ == "__main__":
    main()
