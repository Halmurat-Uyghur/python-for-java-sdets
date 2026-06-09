"""Root conftest.py — shared fixtures, auto-discovered, no imports, no base class.

This file is your TestNG base test class WITHOUT the inheritance. Every test in
this directory subtree can request `catalog` or `cart` just by naming it as an
argument. That name-based injection is the one genuinely new idea in pytest —
once it clicks, you'll resent @BeforeMethod inheritance.
"""

import pytest

from store.cart import Cart, Product


@pytest.fixture
def catalog() -> dict[str, Product]:
    """A small product catalog. Default (function) scope: rebuilt per test."""
    return {
        "BOOK": Product("BOOK", "The Pragmatic Programmer", 3500),
        "PEN": Product("PEN", "Gel Pen", 250),
    }


@pytest.fixture
def cart() -> Cart:
    """A fresh, empty cart per test — your @BeforeMethod setUp(), injected by name."""
    return Cart()
