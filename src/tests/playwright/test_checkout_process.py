import logging
import pytest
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


class TestCheckoutProcess:

    def test_checkout_process(self, page):
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
        
        inventory_page = InventoryPage(page)
        page.wait_for_timeout(1000)
        assert inventory_page.is_visible()
        
        # Add product to cart
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        
        # Navigate to cart and proceed to checkout
        inventory_page.navigate_to_cart()
        cart_page = CartPage(page)
        cart_page.proceed_to_checkout()
        
        # Check that we're on checkout page
        assert page.url.endswith("checkout-step-one.html")
        logger.info("Successfully navigated to checkout page")


if __name__ == '__main__':
    pytest.main([__file__, '-v'])