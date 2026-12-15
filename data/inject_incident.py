"""Exercise 03 helper: simulate a production incident.

Copies the known-good `orders_clean` table into `orders_today`, then breaks it
in one specific way. Run from the repo root:

    python data/inject_incident.py A   # producer bug: 1 in 3 prices negative
    python data/inject_incident.py B   # schema drift: region renamed to country_code
    python data/inject_incident.py C   # CDC replay: every row inserted twice
    python data/inject_incident.py none  # reset: orders_today = clean copy
"""
from __future__ import annotations

import sys
from pathlib import Path

import duckdb

DB_PATH = Path(__file__).resolve().parents[1] / "avocados.duckdb"

INCIDENTS = {
    "A": (
        "producer bug: 1 in 3 prices are negative",
        "UPDATE orders_today SET price_eur = -price_eur WHERE order_id % 3 = 0",
    ),
    "B": (
        "schema drift: region was renamed to country_code",
        "ALTER TABLE orders_today RENAME region TO country_code",
    ),
    "C": (
        "CDC replay: every row was inserted twice",
        "INSERT INTO orders_today SELECT * FROM orders_today",
    ),
    "NONE": ("no incident: orders_today is a clean copy", None),
}


def main() -> None:
    if len(sys.argv) != 2 or sys.argv[1].upper() not in INCIDENTS:
        print(__doc__)
        sys.exit(1)
    if not DB_PATH.exists():
        print("❌  avocados.duckdb not found. Run: python data/generate_dirty_data.py")
        sys.exit(1)

    key = sys.argv[1].upper()
    label, sql = INCIDENTS[key]

    con = duckdb.connect(str(DB_PATH))
    con.execute("DROP TABLE IF EXISTS orders_today")
    con.execute("CREATE TABLE orders_today AS SELECT * FROM orders_clean")
    if sql:
        con.execute(sql)
    rows = con.execute("SELECT COUNT(*) FROM orders_today").fetchone()[0]
    con.close()

    print(f"💥  Incident {key}: {label}")
    print(f"    orders_today now has {rows} rows. Go find out what broke.")


if __name__ == "__main__":
    main()
