"""Typed helpers. `find_price` returns `int | None` — and mypy makes you handle the None."""

from __future__ import annotations

_PRICES: dict[str, int] = {"BOOK": 3999, "PEN": 250}


def find_price(sku: str) -> int | None:
    return _PRICES.get(sku)


def line_total(price_cents: int, qty: int) -> int:
    return price_cents * qty
