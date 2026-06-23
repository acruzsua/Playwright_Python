from __future__ import annotations

from playwright.sync_api import Page


class LoginAssertions:
    def assert_inventory_page_displayed(self, page: Page) -> None:
        assert "/inventory" in page.url, f"Expected inventory page, got {page.url}"

    def assert_login_error_message_displayed(self, page: Page, expected_message: str) -> None:
        locator = page.get_by_text(expected_message, exact=True)
        assert locator.is_visible(), f"Expected login error message {expected_message} to be visible"
