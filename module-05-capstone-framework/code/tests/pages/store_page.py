"""The Store page object — handed to UI tests as a fixture (see conftest.store), not inherited."""

from playwright.sync_api import Page


class StorePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.cart_count = page.get_by_test_id("cart-count")
        self.total = page.get_by_test_id("total")
        self.checkout_button = page.get_by_test_id("checkout")

    def add(self, sku: str) -> None:
        self.page.get_by_test_id(f"add-{sku}").click()

    def checkout(self) -> None:
        self.checkout_button.click()
