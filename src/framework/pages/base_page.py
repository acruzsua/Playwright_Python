from __future__ import annotations

from playwright.sync_api import Locator, Page

from framework.config.settings import Settings
from framework.core.waits import Waits


class BasePage:
    def __init__(self, page: Page, settings: Settings | None = None) -> None:
        self.page = page
        self.settings = settings or Settings.from_env()
        self.waits = Waits(page, self.settings.timeout)

    def navigate_to(self, path: str = "") -> None:
        target = self.settings.base_url.rstrip("/")
        if path:
            target = f"{target}/{path.lstrip('/')}"
        self.page.goto(target)

    def get_test_id_locator(self, data_test_id: str) -> Locator:
        return self.waits.get_test_id_locator(data_test_id)

    def wait_for_test_id(self, data_test_id: str) -> None:
        self.waits.wait_for_test_id(data_test_id)
