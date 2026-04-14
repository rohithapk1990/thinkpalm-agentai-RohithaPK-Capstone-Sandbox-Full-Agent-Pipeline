"""
Test Suite for SauceDemo Logout Functionality
"""
import logging
import pytest
from playwright.sync_api import sync_playwright
from page_objects import LoginPage, InventoryPage, CartPage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TestLogout:
    """Test class for logout scenarios"""
    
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
    
    def test_logout_from_inventory(self, logged_in_page):
        """Test logout from inventory page"""
        inventory_page = InventoryPage(logged_in_page)
        login_page = LoginPage(logged_in_page)
        
        # Perform logout
        inventory_page.logout()
        
        # Verify redirected to login page
        assert logged_in_page.locator(login_page.username_input).is_visible(), "Should be on login page after logout"
        logger.info("Logout from inventory test passed")
    
    def test_logout_from_cart(self, logged_in_page):
        """Test logout from cart page"""
        inventory_page = InventoryPage(logged_in_page)
        cart_page = CartPage(logged_in_page)
        login_page = LoginPage(logged_in_page)
        
        # Add product and navigate to cart
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.navigate_to_cart()
        
        # Perform logout from cart page
        inventory_page.logout()
        
        # Verify redirected to login page
        assert logged_in_page.locator(login_page.username_input).is_visible(), "Should be on login page after logout"
        logger.info("Logout from cart test passed")
    
    def test_session_persistence_after_logout(self, logged_in_page):
        """Test session persistence after logout"""
        inventory_page = InventoryPage(logged_in_page)
        login_page = LoginPage(logged_in_page)
        
        # Logout
        inventory_page.logout()
        
        # Try to access inventory page directly
        logged_in_page.goto("https://www.saucedemo.com/inventory.html")
        logged_in_page.wait_for_load_state('networkidle')
        
        # Should be redirected to login page
        assert logged_in_page.locator(login_page.username_input).is_visible(), "Should be redirected to login page"
        logger.info("Session persistence test passed")
    
    def test_complete_shopping_flow_with_logout(self, logged_in_page):
        """Test complete shopping flow ending with logout"""
        inventory_page = InventoryPage(logged_in_page)
        cart_page = CartPage(logged_in_page)
        login_page = LoginPage(logged_in_page)
        
        # Add products
        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.add_product_to_cart("Sauce Labs Bike Light")
        
        # Navigate to cart and remove one product
        inventory_page.navigate_to_cart()
        cart_page.remove_product_from_cart("Sauce Labs Bike Light")
        
        # Verify cart state
        remaining_products = cart_page.get_cart_products()
        assert len(remaining_products) == 1, "Should have 1 product in cart"
        assert "Sauce Labs Backpack" in remaining_products, "Backpack should still be in cart"
        
        # Logout
        inventory_page.logout()
        
        # Verify redirected to login page
        assert logged_in_page.locator(login_page.username_input).is_visible(), "Should be on login page after logout"
        logger.info("Complete shopping flow with logout test passed")

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
