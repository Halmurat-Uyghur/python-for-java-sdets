"""Nested conftest.py — fixtures scoped to the pricing/ subtree only.

This demonstrates conftest LAYERING: `full_cart` is visible to tests under
tests/pricing/ but not to tests/test_cart.py. The rule that ends all confusion:
put a fixture at the lowest conftest.py shared by everything that needs it.

`full_cart` also shows fixture COMPOSITION — a fixture requesting other fixtures
(`cart`, `catalog`) from the parent conftest. That's dependency injection all
the way down.
"""

import pytest

from store.cart import Cart, Product


@pytest.fixture
def full_cart(cart: Cart, catalog: dict[str, Product]) -> Cart:
    cart.add(catalog["BOOK"], 2)
    cart.add(catalog["PEN"], 1)
    return cart
