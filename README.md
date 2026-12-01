# Order Cancellation API

A FastAPI and SQLite demo that looks up orders, enforces cancellation rules on the server, and checks the saved status in the browser.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
fastapi dev main.py
```

Open http://127.0.0.1:8000 for the demo or http://127.0.0.1:8000/docs for the API.

- `GET /orders/{order_id}` looks up an order and returns its cancellation eligibility.
- `POST /orders/{order_id}/cancel` cancels an order in `processing`. Try `1001` for an eligible order and `1002` for a shipped order.

Run `python db.py` from the project folder to reset the demo orders. SQLite creates `orders.db` locally. The demo uses synthetic data and is intended for local use.
