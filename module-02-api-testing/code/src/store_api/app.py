"""The Store API — the same cart/pricing domain from Module 1, now over HTTP.

You are TESTING this service, not building it. It exists so the lessons have a real
API to point httpx + pydantic + schemathesis at — and it runs in-process, so the
test suite is hermetic (no server, no network, no flake).
"""

from __future__ import annotations

from fastapi import FastAPI, HTTPException

from store_api.models import CheckoutRequest, CheckoutResponse, Product

app = FastAPI(title="Store API", version="1.0.0")

CATALOG: dict[str, Product] = {
    "BOOK": Product(sku="BOOK", name="The Pragmatic Programmer", price_cents=3500),
    "PEN": Product(sku="PEN", name="Gel Pen", price_cents=250),
}
PROMOS = {"WELCOME10": 0.10, "VIP25": 0.25}
BULK_THRESHOLD = 10
BULK_DISCOUNT = 0.10
TAX_RATE = 0.13


@app.get("/products")
def list_products() -> list[Product]:
    return list(CATALOG.values())


@app.get("/products/{sku}")
def get_product(sku: str) -> Product:
    product = CATALOG.get(sku)
    if product is None:
        raise HTTPException(status_code=404, detail=f"No product with sku {sku}")
    return product


@app.post("/checkout")
def checkout(req: CheckoutRequest) -> CheckoutResponse:
    subtotal = 0
    for item in req.items:
        product = CATALOG.get(item.sku)
        if product is None:
            raise HTTPException(status_code=422, detail=f"Unknown sku {item.sku}")
        line = product.price_cents * item.qty
        if item.qty >= BULK_THRESHOLD:
            line = round(line * (1 - BULK_DISCOUNT))
        subtotal += line

    discount = 0
    if req.promo is not None:
        rate = PROMOS.get(req.promo)
        if rate is None:
            raise HTTPException(status_code=422, detail=f"Unknown promo {req.promo}")
        discount = round(subtotal * rate)

    taxed_base = subtotal - discount
    tax = round(taxed_base * TAX_RATE)
    return CheckoutResponse(
        subtotal_cents=subtotal,
        discount_cents=discount,
        tax_cents=tax,
        total_cents=taxed_base + tax,
    )
