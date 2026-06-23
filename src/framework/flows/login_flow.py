from __future__ import annotations

from framework.factories.page_factory import PageFactory
from framework.models.user import User
from framework.pages.login_page import LoginPage


class LoginFlow:
    def __init__(self, page_factory: PageFactory) -> None:
        self.page_factory = page_factory

    def login_with(self, user: User) -> LoginPage:
        login_page = self.page_factory.create_login_page()
        login_page.open()
        login_page.login(user)
        return login_page
