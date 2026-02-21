import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from playwright.sync_api import Page
import allure


@pytest.fixture
def login_page(page:Page):
    return LoginPage(page)


@pytest.fixture
def inventory_page(page:Page):
    return InventoryPage(page)


@pytest.fixture(autouse=True)
def screenshoot_on_failure(page, request):
    yield
    
    if request.node.rep_call.failed:
        screenshot = page.screenshot(full_page=True),
        allure.attach(
            screenshot,
            name ="Screen on failure",
            attachment_type= allure.attachment_type.PNG
        )