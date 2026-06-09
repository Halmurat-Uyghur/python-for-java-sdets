"""Cart behaviour — fixtures, markers, and exception assertions.

Compare side by side with testng-reference/CartTest.java.
"""

import pytest


@pytest.mark.smoke
def test_add_increases_counts(cart, catalog):
    # `cart` and `catalog` are injected fresh — no @BeforeMethod, no fields.
    cart.add(catalog["BOOK"])
    cart.add(catalog["BOOK"])
    assert cart.unit_count == 2  # plain assert; pytest rewrites it to show the diff
    assert cart.line_count == 1


def test_remove_missing_sku_raises(cart):
    # `with pytest.raises(...)` is your @Test(expectedExceptions=...) / assertThrows.
    with pytest.raises(KeyError, match="MILK not in cart"):
        cart.remove("MILK")


@pytest.mark.parametrize("bad_qty", [0, -1, -99])
def test_add_rejects_nonpositive_qty(cart, catalog, bad_qty):
    with pytest.raises(ValueError):
        cart.add(catalog["PEN"], bad_qty)
