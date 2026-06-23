from __future__ import annotations

from framework.pages.cart_page import CartPage
from framework.pages.checkout_page import CheckoutPage


class CheckoutAssertions:
    def assert_cart_page_open(self, cart_page: CartPage) -> None:
        assert cart_page.is_open(), "Expected cart page to be displayed"
        assert cart_page.get_title() == "Your Cart", f"Expected cart title 'Your Cart', got {cart_page.get_title()}"

    def assert_invoice_total_displayed(self, checkout_page: CheckoutPage) -> None:
        total_text = checkout_page.get_total_label_text()
        assert "Total: $" in total_text, f"Expected total label with prefix 'Total: $', got {total_text}"

    def assert_order_success_message_displayed(self, checkout_page: CheckoutPage) -> None:
        assert checkout_page.is_order_successful(), "Expected order success message to be visible"
