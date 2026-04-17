import pytest
import logging
from playwright.sync_api import sync_playwright
from page_objects import LoginPage, InventoryPage, CartPage

logger = logging.getLogger(__name__)

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

class TestLogout:
    def test_successful_logout(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.logout()

        assert login_page.is_visible()
        logger.info("Successfully logged out")

    def test_logout_after_adding_to_cart(self, page):
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)

        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.logout()

        assert login_page.is_visible()
        logger.info("Successfully logged out after adding to cart")

if __name__ == '__main__':
    pytest.main([__file__, '-v'])