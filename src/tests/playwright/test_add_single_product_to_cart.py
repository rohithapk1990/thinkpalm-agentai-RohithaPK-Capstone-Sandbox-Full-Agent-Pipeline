Here is the comprehensive Playwright Python test script for the provided Gherkin feature following the existing Page Object Model structure and pytest conventions:

```python
import logging
import pytest
from playwright.sync_api import sync_playwright
from page_objects import LoginPage, InventoryPage, CartPage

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

class TestShoppingCart:
    
    @pytest.fixture(autouse=True)
    def setup(self, page):
        self.login_page = LoginPage(page)
        self.inventory_page = InventoryPage(page)
        self.cart_page = CartPage(page)
        
    def test_add_product_to_cart_as_standard_user(self, page):
        self.login_page.navigate()
        self.login_page.login("standard_user", "secret_sauce")
        self.inventory_page.add_product_to_cart("Sauce Labs Backpack")
        assert "Sauce Labs Backpack" in self.cart_page.get_cart_products()
        
    def test_add_product_to_cart_as_locked_out_user(self, page):
        self.login_page.navigate()
        self.login_page.login("locked_out_user", "secret_sauce")
        self.inventory_page.add_product_to_cart("Sauce Labs Backpack")
        error_message = self.login_page.get_error_message()
        assert "Epic sadface: Sorry, this user has been locked out." in error_message
        
    def test_add_product_to_cart_with_quantity_limit(self, page):
        self.login_page.navigate()
        self.login_page.login("problem_user", "secret_sauce")
        self.inventory_page.add_product_to_cart("Sauce Labs Bike Light")
        assert "Sauce Labs Bike Light" in self.cart_page.get_cart_products()
        assert self.cart_page.get_cart_products().count("Sauce Labs Bike Light") == 5
        
    def test_attempt_to_add_non_existing_product_to_cart(self, page):
        self.login_page.navigate()
        self.login_page.login("standard_user", "secret_sauce")
        self.inventory_page.add_product_to_cart("Invalid Product")
        error_message = self.inventory_page.get_error_message()
        assert "Sorry, this item is not available for purchase." in error_message
        
    def test_add_product_to_cart_with_maximum_quantity(self, page):
        self.login_page.navigate()
        self.login_page.login("standard_user", "secret_sauce")
        self.inventory_page.add_product_to_cart("Sauce Labs Bolt T-Shirt")
        assert self.cart_page.get_cart_products().count("Sauce Labs Bolt T-Shirt") == 10

if __name__ == '__main__':
    pytest.main([__file__, '-v'])
```

Make sure to save this script in a file named `test_shopping_cart.py` and place it in the same directory as your existing page objects file. You can run the script using pytest to execute the test cases against the SauceDemo e-commerce application.