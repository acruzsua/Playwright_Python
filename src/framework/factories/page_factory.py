from __future__ import annotations

from playwright.sync_api import Page

from framework.config.settings import Settings
from framework.pages.cart_page import CartPage
from framework.pages.checkout_page import CheckoutPage
from framework.pages.inventory_page import InventoryPage
from framework.pages.login_page import LoginPage


class PageFactory:
    def __init__(self, page: Page, settings: Settings | None = None) -> None:
        self.page = page
        self.settings = settings or Settings.from_env()

    def create_login_page(self) -> LoginPage:
        return LoginPage(self.page, self.settings)

    def create_inventory_page(self) -> InventoryPage:
        return InventoryPage(self.page, self.settings)

    def create_cart_page(self) -> CartPage:
        return CartPage(self.page, self.settings)

    def create_checkout_page(self) -> CheckoutPage:
        return CheckoutPage(self.page, self.settings)
