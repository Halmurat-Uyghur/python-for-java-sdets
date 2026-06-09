"""A tiny pure SUT — fast to test, so the suite parallelizes cleanly."""

from __future__ import annotations


def line_total(price_cents: int, qty: int) -> int:
    return price_cents * qty


def cart_total(items: list[tuple[int, int]]) -> int:
    return sum(line_total(price, qty) for price, qty in items)
