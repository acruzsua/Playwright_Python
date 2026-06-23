from __future__ import annotations

from framework.assertions.checkout_assertions import CheckoutAssertions
from framework.builders.buyer_info_builder import BuyerInfoBuilder
from framework.factories.page_factory import PageFactory
from framework.models.buyer_info import BuyerInfo
from framework.models.user import User
from framework.pages.cart_page import CartPage
from framework.pages.checkout_page import CheckoutPage
from framework.pages.inventory_page import InventoryPage
from framework.pages.login_page import LoginPage


class CheckoutFlow:
    def __init__(self, page_factory: PageFactory) -> None:
        self.page_factory = page_factory
        self.checkout_assertions = CheckoutAssertions()

    def complete_purchase(
        self,
        user: User,
        buyer_info: BuyerInfo | None = None,
        sort_index: int = 2,
        expected_sort_value: str = "lohi",
        product_name: str = "onesie",
    ) -> tuple[LoginPage, InventoryPage, CartPage, CheckoutPage]:
        login_page = self.page_factory.create_login_page()
        login_page.open()
        login_page.login(user)

        inventory_page = self.page_factory.create_inventory_page()
        inventory_page.sort_by_index(sort_index)
        assert inventory_page.get_selected_sort_value() == expected_sort_value

        inventory_page.add_product_to_cart(product_name)
        inventory_page.go_to_shopping_cart()

        cart_page = self.page_factory.create_cart_page()
        self.checkout_assertions.assert_cart_page_open(cart_page)
        cart_page.open_checkout()

        checkout_page = self.page_factory.create_checkout_page()
        buyer = buyer_info or BuyerInfoBuilder.default_buyer().build()
        checkout_page.fill_buyer_info(buyer)
        checkout_page.continue_checkout()
        self.checkout_assertions.assert_invoice_total_displayed(checkout_page)
        checkout_page.finish_order()
        self.checkout_assertions.assert_order_success_message_displayed(checkout_page)

        return login_page, inventory_page, cart_page, checkout_page
