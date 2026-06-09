"""Store UI behaviour — web-first assertions, parametrize, and an error path.

Compare with playwright-java-reference/StoreTest.java: the API is identical
(get_by_test_id, .click(), expect(...).to_have_text); only the host language changed.
"""

import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
def test_add_updates_cart_count(store):
    store.add("BOOK")
    store.add("BOOK")
    expect(store.cart_count).to_have_text("2")  # auto-waits — no explicit wait, no sleep


@pytest.mark.parametrize(
    "promo, expected_total",
    [
        (None, "$79.10"),         # 2*3500 = 7000, +13% tax
        ("WELCOME10", "$71.19"),  # 10% off -> 6300, +13% tax
    ],
)
def test_checkout_shows_total(store, promo, expected_total):
    store.add("BOOK")
    store.add("BOOK")
    store.checkout(promo)
    expect(store.total).to_have_text(expected_total)


def test_unknown_promo_shows_error(store):
    store.add("PEN")
    store.checkout("BOGUS")
    expect(store.promo_error).to_be_visible()
    expect(store.promo_error).to_have_text("Unknown promo BOGUS")
    expect(store.total).to_be_hidden()
