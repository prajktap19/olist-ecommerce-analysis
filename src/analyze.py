"""Run the SQL, save charts and build an interactive dashboard."""
import json
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "olist.db"


def query(name):
    with sqlite3.connect(DB) as con:
        return pd.read_sql((ROOT / "sql" / f"{name}.sql").read_text(), con)


def chart(df, x, y, title, name, horizontal=True):
    ax = df.plot(kind="barh" if horizontal else "bar", x=x, y=y, legend=False,
                 color="#2a6f97", title=title, figsize=(9, 4.5))
    if horizontal:
        ax.invert_yaxis()
    plt.tight_layout()
    plt.savefig(ROOT / "images" / f"{name}.png", dpi=150)
    plt.close()


def main():
    names = ["01_kpis", "02_monthly", "03_categories", "04_delivery_reviews", "05_states", "06_repeat"]
    res = {n: query(n) for n in names}
    chart(res["02_monthly"], "month", "revenue_brl", "Monthly revenue (BRL)", "monthly_revenue", False)
    chart(res["03_categories"], "category", "revenue_brl", "Top categories (BRL)", "categories")
    chart(res["04_delivery_reviews"], "delivery", "low_review_pct", "Orders reviewed 1-2 stars (%)", "late_reviews")
    chart(res["05_states"], "state", "late_pct", "Late deliveries by state (%)", "late_by_state")
    for n, df in res.items():
        print(n, df.to_string(index=False), "\n", sep="\n")

    with sqlite3.connect(DB) as con:
        rows = pd.read_sql("SELECT state, month, revenue, score, late FROM delivered", con)
    data = json.dumps(rows.astype(object).where(rows.notna(), None).values.tolist(), separators=(",", ":"))
    html = (ROOT / "dashboard" / "template.html").read_text().replace("__DATA__", data)
    (ROOT / "dashboard" / "index.html").write_text(html)


if __name__ == "__main__":
    main()
