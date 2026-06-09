"""The in-memory product catalog (MUG is out of stock — the 409 path)."""

from __future__ import annotations

from store.models import Product

CATALOG: dict[str, Product] = {
    "BOOK": Product(sku="BOOK", name="Clean Code", price_cents=3999, stock=5, tags=["books"]),
    "PEN": Product(sku="PEN", name="Gel Pen", price_cents=250, stock=200, tags=["stationery"]),
    "MUG": Product(sku="MUG", name="Test Mug", price_cents=1200, stock=0, tags=["kitchen"]),
}
