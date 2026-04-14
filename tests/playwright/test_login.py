"""
Test Suite for SauceDemo Login Functionality
"""
import logging
import pytest
from playwright.sync_api import sync_playwright
from page_objects import LoginPage, InventoryPage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class TestLogin:
    """Test class for login scenarios"""
    
    @pytest.fixture(scope="function")
    def page(self):
        """Fixture to provide page object"""
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            yield page
            browser.close()
    
    def test_successful_login(self, page):
        """Test successful login with valid credentials"""
        login_page = LoginPage(page)
        inventory_page = InventoryPage(page)
        
        # Navigate and login
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
        
        # Verify successful login
        assert inventory_page.is_visible(), "Should be on inventory page after successful login"
        logger.info("Successful login test passed")
    
    def test_invalid_login(self, page):
        """Test login with invalid credentials"""
        login_page = LoginPage(page)
        
        # Navigate and attempt login
        login_page.navigate()
        login_page.login("invalid_user", "wrong_password")
        
        # Verify error message
        error_msg = login_page.get_error_message()
        assert "Username and password do not match" in error_msg, "Should show error message for invalid credentials"
        assert not InventoryPage(page).is_visible(), "Should remain on login page"
        logger.info("Invalid login test passed")
    
    def test_locked_out_user(self, page):
        """Test login with locked out user"""
        login_page = LoginPage(page)
        
        # Navigate and attempt login
        login_page.navigate()
        login_page.login("locked_out_user", "secret_sauce")
        
        # Verify error message
        error_msg = login_page.get_error_message()
        assert "locked out" in error_msg.lower(), "Should show locked out message"
        assert not InventoryPage(page).is_visible(), "Should remain on login page"
        logger.info("Locked out user test passed")
    
    def test_empty_credentials(self, page):
        """Test login with empty credentials"""
        login_page = LoginPage(page)
        
        # Navigate and attempt login with empty credentials
        login_page.navigate()
        login_page.login("", "")
        
        # Verify error message
        error_msg = login_page.get_error_message()
        assert "Username is required" in error_msg, "Should show username required error"
        logger.info("Empty credentials test passed")

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
