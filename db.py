import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).with_name("orders.db")
STARTING_ORDERS = [
    ("1001", "processing"),
    ("1002", "shipped"),
    ("1003", "delivered"),
    ("1004", "cancelled"),
]


def init_db():
    with closing(sqlite3.connect(DB_PATH)) as db, db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                order_id TEXT PRIMARY KEY,
                status TEXT NOT NULL
            )
        """)
        db.executemany(
            "INSERT OR IGNORE INTO orders (order_id, status) VALUES (?, ?)",
            STARTING_ORDERS,
        )

def reset_orders():
    init_db()
    with closing(sqlite3.connect(DB_PATH)) as db, db:
        db.executemany(
            "UPDATE orders SET status = ? WHERE order_id = ?",
            [(status, order_id) for order_id, status in STARTING_ORDERS],
        )


if __name__ == "__main__":
    reset_orders()
    print("Demo orders reset.")