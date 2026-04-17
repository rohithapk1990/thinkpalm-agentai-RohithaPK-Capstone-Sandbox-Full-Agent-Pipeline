"""
Test Suite for SauceDemo Shopping Cart Functionality
"""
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
def page(browser):
    page = browser.new_page()
    yield page
    page.close()


class TestShoppingCart:
    """Test class for shopping cart scenarios"""
    
    @pytest.fixture(autouse=True)
    def setup(self, page):
        """Setup login for each test"""
        self.login_page = LoginPage(page)
        self.login_page.navigate()
        self.login_page.login("standard_user", "secret_sauce")
    
    def test_add_multiple_products(self, page):
        """Test adding multiple products to cart"""
        inventory_page = InventoryPage(page)
        
        # Add multiple products
        products_to_add = ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt"]
        for product in products_to_add:
            inventory_page.add_product_to_cart(product)
        
        # Verify cart count
        assert inventory_page.get_cart_count() == 3, f"Expected 3 items in cart, got {inventory_page.get_cart_count()}"
        logger.info("Add multiple products test passed")
    
    def test_remove_single_product(self, page):
        """Test removing single product from cart"""
        inventory_page = InventoryPage(page)
        cart_page = CartPage(page)
        
        # Add products first
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.add_product_to_cart("Sauce Labs Bike Light")
        inventory_page.add_product_to_cart("Sauce Labs Bolt T-Shirt")
        
        # Navigate to cart and remove one product
        inventory_page.navigate_to_cart()
        cart_page.remove_product_from_cart("Sauce Labs Bike Light")
        
        # Verify cart state
        remaining_products = cart_page.get_cart_products()
        assert len(remaining_products) == 2, f"Expected 2 items in cart, got {len(remaining_products)}"
        assert "Sauce Labs Bike Light" not in remaining_products, "Removed product should not be in cart"
        assert "Sauce Labs Backpack" in remaining_products, "Backpack should still be in cart"
        assert "Sauce Labs Bolt T-Shirt" in remaining_products, "T-Shirt should still be in cart"
        logger.info("Remove single product test passed")
    
    def test_remove_all_products(self, page):
        """Test removing all products from cart"""
        inventory_page = InventoryPage(page)
        cart_page = CartPage(page)
        
        # Add products
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.add_product_to_cart("Sauce Labs Bike Light")
        
        # Navigate to cart and remove all products
        inventory_page.navigate_to_cart()
        cart_page.remove_product_from_cart("Sauce Labs Backpack")
        cart_page.remove_product_from_cart("Sauce Labs Bike Light")
        
        # Verify cart is empty
        remaining_products = cart_page.get_cart_products()
        assert len(remaining_products) == 0, "Cart should be empty"
        assert inventory_page.get_cart_count() == 0, "Cart badge should not be visible"
        logger.info("Remove all products test passed")
    
    def test_navigate_to_cart_with_items(self, page):
        """Test navigating to cart with items"""
        inventory_page = InventoryPage(page)
        cart_page = CartPage(page)
        
        # Add product and navigate to cart
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.navigate_to_cart()
        
        # Verify cart contents
        cart_products = cart_page.get_cart_products()
        assert "Sauce Labs Backpack" in cart_products, "Added product should be in cart"
        logger.info("Navigate to cart with items test passed")
    
    def test_add_and_remove_immediately(self, page):
        """Test adding product then removing immediately"""
        inventory_page = InventoryPage(page)
        
        # Add product then remove immediately
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        
        # Remove from inventory page
        products = page.locator(".inventory_item_name")
        for i in range(products.count()):
            if products.nth(i).text_content() == "Sauce Labs Backpack":
                product_element = products.nth(i)
                remove_button = product_element.locator("xpath=../../../..").locator("button[data-test^='remove-']").first
                remove_button.click()
                page.wait_for_timeout(500)
                break
        
        # Verify cart is empty
        assert inventory_page.get_cart_count() == 0, "Cart should be empty after immediate removal"
        logger.info("Add and remove immediately test passed")

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
