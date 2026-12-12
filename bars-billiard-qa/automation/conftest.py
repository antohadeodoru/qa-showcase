from playwright.sync_api import Page
import pytest

@pytest.fixture
def homepage(page: Page):
    page.goto("/")
    return page