"""The UI layer — Playwright drives the page, which calls the same API httpx tested.

add -> checkout -> total crosses UI -> API -> UI: the integration only the browser catches.
"""

import pytest
from playwright.sync_api import expect

from pages.store_page import StorePage


@pytest.mark.ui
def test_add_and_checkout(store: StorePage) -> None:
    store.add("BOOK")
    expect(store.cart_count).to_have_text("1")   # web-first assertion, auto-waits
    store.checkout()
    expect(store.total).to_have_text("$39.99")
