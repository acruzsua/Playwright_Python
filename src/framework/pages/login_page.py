from __future__ import annotations

from playwright.sync_api import Locator, Page

from framework.config.settings import Settings
from framework.models.user import User
from framework.pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page, settings: Settings | None = None) -> None:
        super().__init__(page, settings)
        self.username_input: Locator = self.get_test_id_locator("username")
        self.password_input: Locator = self.get_test_id_locator("password")
        self.login_button: Locator = self.get_test_id_locator("login-button")
        self.error_message = self.page.get_by_text(
            "Epic sadface: Username and password do not match any user in this service",
            exact=True,
        )

    def open(self) -> None:
        self.navigate_to("")

    def login(self, user: User) -> None:
        self.username_input.fill(user.username)
        self.password_input.fill(user.password)
        self.login_button.click()

    def is_login_successful(self) -> bool:
        return "/inventory" in self.page.url

    def is_login_failed(self) -> bool:
        return self.error_message.is_visible()

    def get_error_message(self) -> str:
        return self.error_message.text_content() or ""
