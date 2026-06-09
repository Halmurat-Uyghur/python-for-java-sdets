"""Pricing rules — the parametrize lesson in practice.

Compare with testng-reference/PricingTest.java: the @DataProvider table below
becomes a one-line decorator, and each row is reported as its own test.
"""

import pytest

from store.pricing import InvalidPromoError, apply_promo, subtotal_cents


@pytest.mark.parametrize(
    "code, expected_cents",
    [
        (None, 10_000),        # no promo
        ("WELCOME10", 9_000),  # 10% off
        ("VIP25", 7_500),      # 25% off
    ],
)
def test_apply_promo(code, expected_cents):
    assert apply_promo(10_000, code) == expected_cents


def test_unknown_promo_raises():
    with pytest.raises(InvalidPromoError, match="BOGUS"):
        apply_promo(10_000, "BOGUS")


@pytest.mark.regression
def test_full_cart_subtotal(full_cart, catalog):
    # full_cart comes from tests/pricing/conftest.py — the nested, layered fixture.
    assert subtotal_cents(full_cart, catalog) == 2 * 3500 + 250
