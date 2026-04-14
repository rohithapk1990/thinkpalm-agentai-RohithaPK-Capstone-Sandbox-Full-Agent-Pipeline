"""
Test Suite for SauceDemo Shopping Cart Functionality
"""
import logging
import pytest
from playwright.sync_api import sync_playwright
from page_objects import LoginPage, InventoryPage, CartPage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TestShoppingCart:
    """Test class for shopping cart scenarios"""
    
    @pytest.fixture(scope="function")
    def logged_in_page(self):
        """Fixture to provide logged-in page object"""
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            
            # Login setup
            login_page = LoginPage(page)
            login_page.navigate()
            login_page.login("standard_user", "secret_sauce")
            
            yield page
            browser.close()
    
    def test_add_multiple_products(self, logged_in_page):
        """Test adding multiple products to cart"""
        inventory_page = InventoryPage(logged_in_page)
        
        # Add multiple products
        products_to_add = ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt"]
        for product in products_to_add:
            inventory_page.add_product_to_cart(product)
        
        # Verify cart count
        assert inventory_page.get_cart_count() == 3, f"Expected 3 items in cart, got {inventory_page.get_cart_count()}"
        logger.info("Add multiple products test passed")
    
    def test_remove_single_product(self, logged_in_page):
        """Test removing single product from cart"""
        inventory_page = InventoryPage(logged_in_page)
        cart_page = CartPage(logged_in_page)
        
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
    
    def test_remove_all_products(self, logged_in_page):
        """Test removing all products from cart"""
        inventory_page = InventoryPage(logged_in_page)
        cart_page = CartPage(logged_in_page)
        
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
    
    def test_navigate_to_cart_with_items(self, logged_in_page):
        """Test navigating to cart with items"""
        inventory_page = InventoryPage(logged_in_page)
        cart_page = CartPage(logged_in_page)
        
        # Add product and navigate to cart
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.navigate_to_cart()
        
        # Verify cart contents
        cart_products = cart_page.get_cart_products()
        assert "Sauce Labs Backpack" in cart_products, "Added product should be in cart"
        logger.info("Navigate to cart with items test passed")
    
    def test_add_and_remove_immediately(self, logged_in_page):
        """Test adding product then removing immediately"""
        inventory_page = InventoryPage(logged_in_page)
        
        # Add product then remove immediately
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        
        # Remove from inventory page
        products = logged_in_page.locator(".inventory_item_name")
        for i in range(products.count()):
            if products.nth(i).text_content() == "Sauce Labs Backpack":
                product_element = products.nth(i)
                remove_button = product_element.locator("xpath=../../../..").locator("button[data-test^='remove-']").first()
                remove_button.click()
                logged_in_page.wait_for_timeout(500)
                break
        
        # Verify cart is empty
        assert inventory_page.get_cart_count() == 0, "Cart should be empty after immediate removal"
        logger.info("Add and remove immediately test passed")

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
