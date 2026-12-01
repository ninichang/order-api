import sqlite3
from contextlib import closing
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from db import DB_PATH, init_db

app = FastAPI()
init_db()


@app.get("/", include_in_schema=False)
def order_page():
    return FileResponse(
        Path(__file__).with_name("index.html"),
        media_type="text/html",
    )


def read_status(db, order_id):
    row = db.execute(
        "SELECT status FROM orders WHERE order_id = ?", (order_id,)
    ).fetchone()
    return row[0] if row else None


@app.get("/orders/{order_id}")
def get_order(order_id: str):
    with closing(sqlite3.connect(DB_PATH)) as db:
        status = read_status(db, order_id)

    if status is None:
        raise HTTPException(status_code=404, detail="Order not found")

    return {
        "order_id": order_id,
        "status": status,
        "can_cancel": status == "processing",
    }


@app.post("/orders/{order_id}/cancel")
def cancel_order(order_id: str):
    with closing(sqlite3.connect(DB_PATH)) as db, db:
        updated = db.execute(
            "UPDATE orders SET status = ? WHERE order_id = ? AND status = ?",
            ("cancelled", order_id, "processing"),
        )
        if updated.rowcount == 1:
            return {"order_id": order_id, "status": "cancelled"}

        status = read_status(db, order_id)
        if status is None:
            raise HTTPException(status_code=404, detail="Order not found")
        if status == "cancelled":
            return {
                "order_id": order_id,
                "status": "cancelled",
                "result": "already_cancelled",
            }

        raise HTTPException(
            status_code=409,
            detail=f"Cannot cancel an order with status '{status}'",
        )