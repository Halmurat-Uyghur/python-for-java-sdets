"""Product + the in-memory catalog (lessons 02 & 03)."""

from __future__ import annotations

from dataclasses import dataclass, field

from store.money import Money


@dataclass
class Product:
    sku: str
    name: str
    price: Money
    stock: int
    tags: set[str] = field(default_factory=set)


CATALOG: dict[str, Product] = {
    "BOOK": Product("BOOK", "Clean Code", Money.of(39.99), stock=5, tags={"books", "bestseller"}),
    "PEN": Product("PEN", "Gel Pen", Money.of(2.50), stock=200, tags={"stationery"}),
    "MUG": Product("MUG", "Test Mug", Money.of(12.00), stock=0, tags={"kitchen", "bestseller"}),
}
