"""A tiny shopping cart and product — the system under test for Module 1.

Pure Python, no I/O, so the tests run anywhere in milliseconds. Everything you
learn against this (fixtures, parametrize, markers) you'll later point at real
browsers and APIs — the pytest mechanics are identical.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Product:
    """An immutable catalog item. (Your Java `record` / Lombok `@Value`.)"""

    sku: str
    name: str
    price_cents: int


@dataclass
class Cart:
    """A mutable cart keyed by SKU. A fresh one per test is the `cart` fixture."""

    items: dict[str, int] = field(default_factory=dict)

    def add(self, product: Product, qty: int = 1) -> None:
        if qty <= 0:
            raise ValueError(f"qty must be positive, got {qty}")
        self.items[product.sku] = self.items.get(product.sku, 0) + qty

    def remove(self, sku: str) -> None:
        try:
            del self.items[sku]
        except KeyError:
            # EAFP: try the happy path, translate the failure into a clear error.
            raise KeyError(f"{sku} not in cart") from None

    @property
    def line_count(self) -> int:
        return len(self.items)

    @property
    def unit_count(self) -> int:
        return sum(self.items.values())
