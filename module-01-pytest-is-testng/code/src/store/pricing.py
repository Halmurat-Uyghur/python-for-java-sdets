"""Pricing rules as pure functions — ideal targets for parametrized tests.

A pure function (no state, no I/O) is the easiest thing to test with
@pytest.mark.parametrize: one function, many rows of (input -> expected). This
is exactly what a TestNG @DataProvider feeds, with far less ceremony.
"""

from __future__ import annotations

from store.cart import Cart, Product

BULK_THRESHOLD = 10
BULK_DISCOUNT = 0.10  # 10% off any line with >= 10 units
TAX_RATE = 0.13

PROMO_CODES: dict[str, float] = {"WELCOME10": 0.10, "VIP25": 0.25}


class InvalidPromoError(Exception):
    """Raised when a promo code is not recognised."""

    def __init__(self, code: str) -> None:
        super().__init__(f"Unknown promo code: {code}")
        self.code = code


def subtotal_cents(cart: Cart, catalog: dict[str, Product]) -> int:
    total = 0
    for sku, qty in cart.items.items():
        line = catalog[sku].price_cents * qty
        if qty >= BULK_THRESHOLD:
            line = round(line * (1 - BULK_DISCOUNT))
        total += line
    return total


def apply_promo(amount_cents: int, code: str | None) -> int:
    if code is None:
        return amount_cents
    try:
        discount = PROMO_CODES[code]
    except KeyError:
        raise InvalidPromoError(code) from None
    return round(amount_cents * (1 - discount))


def total_cents(cart: Cart, catalog: dict[str, Product], promo: str | None = None) -> int:
    after_promo = apply_promo(subtotal_cents(cart, catalog), promo)
    return round(after_promo * (1 + TAX_RATE))
