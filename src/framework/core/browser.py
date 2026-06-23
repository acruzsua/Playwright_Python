from __future__ import annotations

from playwright.sync_api import Page, sync_playwright

from framework.config.settings import Settings


class BrowserManager:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._playwright = None
        self._browser = None
        self._context = None

    def start(self) -> Page:
        self._playwright = sync_playwright().start()
        browser_type = getattr(self._playwright, self.settings.browser)
        self._browser = browser_type.launch(headless=self.settings.headless)
        self._context = self._browser.new_context()
        return self._context.new_page()

    def stop(self) -> None:
        if self._context is not None:
            self._context.close()
        if self._browser is not None:
            self._browser.close()
        if self._playwright is not None:
            self._playwright.stop()
