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

class TestRemoveSingleProductFromCart:

    def test_remove_single_product_from_cart(self, page):
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
        
        inventory_page = InventoryPage(page)
        page.wait_for_timeout(1000)
        assert inventory_page.is_visible()
        
        # Add product to cart
        product_name = "Sauce Labs Backpack"
        inventory_page.add_product_to_cart(product_name)
        
        # Navigate to cart and remove product
        inventory_page.navigate_to_cart()
        cart_page = CartPage(page)
        cart_page.remove_product_from_cart(product_name)
        
        # Check if product is successfully removed
        cart_products = cart_page.get_cart_products()
        assert len(cart_products) == 0
        logger.info("Successfully removed product from cart")

if __name__ == '__main__':
    pytest.main([__file__, '-v'])