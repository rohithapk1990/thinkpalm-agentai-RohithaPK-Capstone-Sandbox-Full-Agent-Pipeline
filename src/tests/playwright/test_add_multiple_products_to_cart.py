import logging
import pytest
from playwright.sync_api import sync_playwright

from page_objects import LoginPage, InventoryPage, CartPage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture
def context(browser):
    page = browser.new_page()
    yield page
    page.close()


class TestAddMultipleProductsToCart:
    def test_add_multiple_products_to_cart(self, context):
        login_page = LoginPage(context)
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")

        inventory_page = InventoryPage(context)
        assert inventory_page.is_visible(), "Inventory page not visible"

        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.add_product_to_cart("Sauce Labs Bike Light")

        cart_count = inventory_page.get_cart_count()
        assert cart_count == 2, "Incorrect cart count"
        logger.info("Successfully added multiple products to cart")

if __name__ == '__main__':
    pytest.main([__file__, '-v'])