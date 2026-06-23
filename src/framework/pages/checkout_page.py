from __future__ import annotations

from playwright.sync_api import Locator, Page

from framework.config.settings import Settings
from framework.models.buyer_info import BuyerInfo
from framework.pages.base_page import BasePage


class CheckoutPage(BasePage):
    def __init__(self, page: Page, settings: Settings | None = None) -> None:
        super().__init__(page, settings)
        self.first_name_input: Locator = self.get_test_id_locator("firstName")
        self.last_name_input: Locator = self.get_test_id_locator("lastName")
        self.postal_code_input: Locator = self.get_test_id_locator("postalCode")
        self.continue_button: Locator = self.get_test_id_locator("continue")
        self.total_label: Locator = self.get_test_id_locator("total-label")
        self.finish_button: Locator = self.get_test_id_locator("finish")
        self.success_message = self.page.get_by_text("Thank you for your order!", exact=True)

    def fill_buyer_info(self, buyer_info: BuyerInfo) -> None:
        self.first_name_input.fill(buyer_info.first_name)
        self.last_name_input.fill(buyer_info.last_name)
        self.postal_code_input.fill(buyer_info.postal_code)

    def continue_checkout(self) -> None:
        self.continue_button.click()

    def get_total_label_text(self) -> str:
        return self.total_label.text_content() or ""

    def finish_order(self) -> None:
        self.finish_button.click()

    def is_order_successful(self) -> bool:
        return self.success_message.is_visible()
