from __future__ import annotations

from playwright.sync_api import Locator, Page


class Waits:
    def __init__(self, page: Page, timeout: int) -> None:
        self.page = page
        self.timeout = timeout

    def get_test_id_locator(self, data_test_id: str) -> Locator:
        return self.page.locator(f"[data-test='{data_test_id}']")

    def wait_for_test_id(self, data_test_id: str) -> None:
        self.page.wait_for_load_state("domcontentloaded")
        self.get_test_id_locator(data_test_id).wait_for(state="visible", timeout=self.timeout)
