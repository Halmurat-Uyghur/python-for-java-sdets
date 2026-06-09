"""The Store page object.

In Java you'd put these locators in a class with a base-class setup. In Python the
page object is plain — and it's handed to tests as a FIXTURE (see conftest.py), not
inherited. The Playwright API is identical to Playwright-Java; only the host language
changed: get_by_test_id, get_by_role, .click(), .fill().
"""

from playwright.sync_api import Page


class StorePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        # Locators are lazy — defining one doesn't touch the page; it resolves on use.
        self.cart_count = page.get_by_test_id("cart-count")
        self.total = page.get_by_test_id("total")
        self.promo_error = page.get_by_test_id("promo-error")
        self.promo_input = page.get_by_test_id("promo")
        self.checkout_button = page.get_by_role("button", name="Checkout")

    def add(self, sku: str) -> None:
        self.page.get_by_test_id(f"add-{sku}").click()

    def checkout(self, promo: str | None = None) -> None:
        if promo is not None:
            self.promo_input.fill(promo)
        self.checkout_button.click()
