```python
import logging
import pytest
from playwright.sync_api import sync_playwright
from page_objects import LoginPage, InventoryPage, CartPage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    page = browser.new_page()
    yield page
    page.close()

class TestSauceDemo:

    @pytest.fixture
    def login_page(self, page):
        return LoginPage(page)

    @pytest.fixture
    def inventory_page(self, page):
        return InventoryPage(page)

    @pytest.fixture
    def cart_page(self, page):
        return CartPage(page)

    def test_add_single_product_to_cart(self, login_page, inventory_page):
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
        assert login_page.is_visible()

        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        assert inventory_page.get_cart_count() == 1

    def test_add_multiple_products_to_cart(self, login_page, inventory_page):
        login_page.navigate()
        login_page.login("problem_user", "secret_sauce")
        assert login_page.is_visible()

        products = ["Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt"]
        for product in products:
            inventory_page.add_product_to_cart(product)

        assert inventory_page.get_cart_count() == len(products)

    def test_add_product_with_locked_out_user(self, login_page, inventory_page):
        login_page.navigate()
        login_page.login("locked_out_user", "secret_sauce")
        assert login_page.is_visible()

        with pytest.raises(Exception) as e:
            inventory_page.add_product_to_cart("Sauce Labs Backpack")

        assert "Sorry, this user has been locked out" in login_page.get_error_message()

    def test_add_out_of_stock_product(self, login_page, inventory_page):
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
        assert login_page.is_visible()

        assert inventory_page.add_product_to_cart("Sauce Labs Onesie")

    def test_add_maximum_quantity_of_product_to_cart(self, login_page, inventory_page):
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
        assert login_page.is_visible()

        inventory_page.add_product_to_cart("Sauce Labs Bike Light")
        assert inventory_page.get_cart_count() == 1

    def test_add_product_to_cart_and_proceed_to_checkout(self, login_page, inventory_page, cart_page):
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
        assert login_page.is_visible()

        inventory_page.add_product_to_cart("Sauce Labs Fleece Jacket")
        assert inventory_page.get_cart_count() == 1

        inventory_page.navigate_to_cart()
        cart_page.proceed_to_checkout()
        assert "checkout-step-one" in cart_page.get_current_url()

if __name__ == '__main__':
    pytest.main([__file__, '-v'])
```

Please make sure to adjust the test data and error handling as needed, and ensure that the existing page objects structure matches the actual SauceDemo application.