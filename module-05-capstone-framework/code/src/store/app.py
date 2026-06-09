"""The Store app — one FastAPI service exposing a JSON API AND serving the HTML UI.

You are TESTING this, not building it. The API is hit by httpx (Module 2 patterns);
the UI at `/` is driven by Playwright (Module 3 patterns) — and the UI calls this same
API, so the two test layers exercise one running app. That's the capstone's whole point.
"""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse

from store.catalog import CATALOG
from store.models import CheckoutRequest, CheckoutResponse, Line, Product

app = FastAPI(title="Store", version="1.0.0")
_INDEX_HTML = (Path(__file__).parent / "static" / "index.html").read_text()


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return _INDEX_HTML


@app.get("/api/products")
def list_products() -> list[Product]:
    return list(CATALOG.values())


@app.post("/api/checkout")
def checkout(req: CheckoutRequest) -> CheckoutResponse:
    lines: list[Line] = []
    total = 0
    for item in req.items:
        product = CATALOG.get(item.sku)
        if product is None:
            raise HTTPException(status_code=404, detail=f"Unknown sku {item.sku}")
        if item.qty > product.stock:
            raise HTTPException(
                status_code=409, detail=f"{item.sku}: only {product.stock} in stock"
            )
        subtotal = product.price_cents * item.qty
        lines.append(Line(sku=item.sku, qty=item.qty, subtotal_cents=subtotal))
        total += subtotal
    return CheckoutResponse(lines=lines, total_cents=total)
