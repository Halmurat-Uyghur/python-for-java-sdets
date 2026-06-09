"""Cart + LineItem (lessons 04 & 06)."""

from __future__ import annotations

from dataclasses import dataclass, field

from store.catalog import Product
from store.errors import OutOfStockError
from store.money import Money


@dataclass
class LineItem:
    product: Product
    qty: int = 1

    @property
    def subtotal(self) -> Money:
        return Money(self.product.price.cents * self.qty)


@dataclass
class Cart:
    items: list[LineItem] = field(default_factory=list)

    def add(self, product: Product, qty: int = 1) -> None:
        if qty > product.stock:
            raise OutOfStockError(
                f"{product.sku}: asked for {qty}, only {product.stock} in stock"
            )
        self.items.append(LineItem(product, qty))

    def total(self) -> Money:
        total = Money(0)
        for item in self.items:
            total = total + item.subtotal
        return total
