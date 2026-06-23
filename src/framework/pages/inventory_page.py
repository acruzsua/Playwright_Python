from __future__ import annotations

from playwright.sync_api import Locator, Page

from framework.config.settings import Settings
from framework.pages.base_page import BasePage


class InventoryPage(BasePage):
    def __init__(self, page: Page, settings: Settings | None = None) -> None:
        super().__init__(page, settings)
        self.product_sort_dropdown: Locator = self.get_test_id_locator("product-sort-container")
        self.shopping_cart_icon: Locator = self.get_test_id_locator("shopping-cart-link")
        self.products = {
            "onesie": self.get_test_id_locator("add-to-cart-sauce-labs-onesie"),
            "bike-light": self.get_test_id_locator("add-to-cart-sauce-labs-bike-light"),
            "bolt-tshirt": self.get_test_id_locator("add-to-cart-sauce-labs-bolt-t-shirt"),
            "red-tshirt": self.get_test_id_locator(
                "add-to-cart-test.allthethings()-t-shirt-(red)"
            ),
            "backpack": self.get_test_id_locator("add-to-cart-sauce-labs-backpack"),
            "fleece-jacket": self.get_test_id_locator("add-to-cart-sauce-labs-fleece-jacket"),
        }

    def sort_by_index(self, index: int) -> None:
        self.product_sort_dropdown.select_option(index=index)

    def get_selected_sort_value(self) -> str:
        return self.product_sort_dropdown.input_value()

    def add_product_to_cart(self, product_name: str) -> None:
        if product_name not in self.products:
            raise ValueError(f"Unknown product name: {product_name}")
        self.products[product_name].click()

    def go_to_shopping_cart(self) -> None:
        self.shopping_cart_icon.click()
