from __future__ import annotations

from pytest_bdd import given, then, when

from framework.assertions.login_assertions import LoginAssertions
from framework.builders.user_builder import UserBuilder
from framework.flows.login_flow import LoginFlow


@given("the user is on the SauceDemo login page")
def given_user_on_login_page(page_factory) -> None:
    login_page = page_factory.create_login_page()
    login_page.open()


@when("the user logs in with valid credentials")
def when_user_logs_in_with_valid_credentials(page_factory) -> None:
    login_flow = LoginFlow(page_factory)
    user = UserBuilder.standard_user().build()
    login_flow.login_with(user)


@when("the user logs in with invalid credentials")
def when_user_logs_in_with_invalid_credentials(page_factory) -> None:
    login_flow = LoginFlow(page_factory)
    user = UserBuilder.invalid_user().build()
    login_flow.login_with(user)


@then("the inventory page should be displayed")
def then_inventory_page_should_be_displayed(page) -> None:
    LoginAssertions().assert_inventory_page_displayed(page)


@then("the login error message should be displayed")
def then_login_error_message_should_be_displayed(page) -> None:
    LoginAssertions().assert_login_error_message_displayed(
        page,
        "Epic sadface: Username and password do not match any user in this service",
    )
