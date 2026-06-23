from __future__ import annotations

from pytest_bdd import parsers, then, when

from framework.assertions.checkout_assertions import CheckoutAssertions
from framework.builders.buyer_info_builder import BuyerInfoBuilder


@when(parsers.parse('the user sorts the inventory by index {index:d} and expects "{expected_value}"'))
def when_user_sorts_inventory(page_factory, index: int, expected_value: str) -> None:
    inventory_page = page_factory.create_inventory_page()
    inventory_page.sort_by_index(index)
    assert inventory_page.get_selected_sort_value() == expected_value


@when(parsers.parse('the user adds "{product_name}" to the cart'))
def when_user_adds_product_to_cart(page_factory, product_name: str) -> None:
    inventory_page = page_factory.create_inventory_page()
    inventory_page.add_product_to_cart(product_name)


@when("the user opens the cart")
def when_user_opens_cart(page_factory) -> None:
    inventory_page = page_factory.create_inventory_page()
    inventory_page.go_to_shopping_cart()


@when("the user proceeds to checkout")
def when_user_proceeds_to_checkout(page_factory) -> None:
    cart_page = page_factory.create_cart_page()
    CheckoutAssertions().assert_cart_page_open(cart_page)
    cart_page.open_checkout()


@when(
    parsers.parse(
        'the user fills buyer information with first name "{first_name}", last name "{last_name}", and postal code "{postal_code}"'
    )
)
def when_user_fills_buyer_information(
    page_factory,
    first_name: str,
    last_name: str,
    postal_code: str,
) -> None:
    checkout_page = page_factory.create_checkout_page()
    buyer = BuyerInfoBuilder(
        first_name=first_name,
        last_name=last_name,
        postal_code=postal_code,
    ).build()
    checkout_page.fill_buyer_info(buyer)


@when("the user continues checkout")
def when_user_continues_checkout(page_factory) -> None:
    checkout_page = page_factory.create_checkout_page()
    checkout_page.continue_checkout()


@then("the invoice total should be displayed")
def then_invoice_total_should_be_displayed(page_factory) -> None:
    checkout_page = page_factory.create_checkout_page()
    CheckoutAssertions().assert_invoice_total_displayed(checkout_page)


@when("the user finishes the order")
def when_user_finishes_the_order(page_factory) -> None:
    checkout_page = page_factory.create_checkout_page()
    checkout_page.finish_order()


@then("the order success message should be displayed")
def then_order_success_message_should_be_displayed(page_factory) -> None:
    checkout_page = page_factory.create_checkout_page()
    CheckoutAssertions().assert_order_success_message_displayed(checkout_page)
