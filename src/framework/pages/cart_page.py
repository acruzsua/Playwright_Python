from __future__ import annotations

from playwright.sync_api import Locator, Page

from framework.config.settings import Settings
from framework.pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page: Page, settings: Settings | None = None) -> None:
        super().__init__(page, settings)
        self.checkout_button: Locator = self.get_test_id_locator("checkout")
        self.cart_title: Locator = self.get_test_id_locator("title")

    def is_open(self) -> bool:
        return self.cart_title.is_visible()

    def open_checkout(self) -> None:
        self.checkout_button.click()

    def get_title(self) -> str:
        return self.cart_title.text_content() or ""
