import pytest

from framework.config.settings import Settings
from framework.core.browser import BrowserManager
from framework.factories.page_factory import PageFactory

pytest_plugins = ["tests.steps.login_steps", "tests.steps.checkout_steps"]


@pytest.fixture(scope="session")
def settings() -> Settings:
    return Settings.from_env()


@pytest.fixture()
def browser_manager(settings: Settings) -> BrowserManager:
    return BrowserManager(settings)


@pytest.fixture()
def page(browser_manager: BrowserManager):
    page = browser_manager.start()
    yield page
    browser_manager.stop()


@pytest.fixture()
def page_factory(page, settings: Settings) -> PageFactory:
    return PageFactory(page, settings)
