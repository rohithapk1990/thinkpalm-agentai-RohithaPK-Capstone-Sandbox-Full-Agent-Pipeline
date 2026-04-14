import logging
import pytest
from playwright.sync_api import Page, expect
import time

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SauceDemoPage:
    """Page Object Model for SauceDemo application"""
    
    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://www.saucedemo.com"
        
        # Login page selectors
        self.username_input = "#user-name"
        self.password_input = "#password"
        self.login_button = "#login-button"
        self.error_message = "[data-test='error']"
        
        # Inventory page selectors
        self.inventory_container = ".inventory_list"
        self.product_title = ".inventory_item_name"
        self.add_to_cart_button = "button[data-test^='add-to-cart-']"
        self.remove_button = "button[data-test^='remove-']"
        self.cart_badge = ".shopping_cart_badge"
        self.cart_icon = ".shopping_cart_link"
        self.menu_button = "#react-burger-menu-btn"
        self.logout_link = "#logout_sidebar_link"
        
        # Cart page selectors
        self.cart_item = ".cart_item"
        self.cart_item_name = ".inventory_item_name"
        self.continue_shopping_button = "#continue-shopping"
        self.checkout_button = "#checkout"

    def navigate_to_login(self):
        """Navigate to the login page"""
        logger.info("Navigating to SauceDemo login page")
        self.page.goto(self.base_url)
        self.page.wait_for_load_state('networkidle')

    def login(self, username: str, password: str):
        """Perform login with given credentials"""
        logger.info(f"Attempting login with username: {username}")
        try:
            self.page.fill(self.username_input, username)
            self.page.fill(self.password_input, password)
            self.page.click(self.login_button)
            self.page.wait_for_load_state('networkidle')
            logger.info("Login attempt completed")
        except Exception as e:
            logger.error(f"Login failed: {str(e)}")
            raise

    def get_error_message(self) -> str:
        """Get error message text if present"""
        try:
            error_element = self.page.locator(self.error_message)
            if error_element.is_visible():
                return error_element.text_content()
            return ""
        except:
            return ""

    def is_on_inventory_page(self) -> bool:
        """Check if user is on inventory page"""
        try:
            return self.page.locator(self.inventory_container).is_visible()
        except:
            return False

    def add_product_to_cart(self, product_name: str):
        """Add specific product to cart"""
        logger.info(f"Adding product to cart: {product_name}")
        try:
            # Find product by name and click its add to cart button
            products = self.page.locator(self.product_title)
            for i in range(products.count()):
                if products.nth(i).text_content() == product_name:
                    product_element = products.nth(i)
                    add_button = product_element.locator("xpath=../../../..").locator(self.add_to_cart_button)
                    add_button.click()
                    self.page.wait_for_timeout(500)  # Wait for cart update
                    logger.info(f"Successfully added {product_name} to cart")
                    return True
            raise Exception(f"Product {product_name} not found")
        except Exception as e:
            logger.error(f"Failed to add product {product_name}: {str(e)}")
            raise

    def get_cart_count(self) -> int:
        """Get number of items in cart"""
        try:
            cart_badge_element = self.page.locator(self.cart_badge)
            if cart_badge_element.is_visible():
                return int(cart_badge_element.text_content())
            return 0
        except:
            return 0

    def navigate_to_cart(self):
        """Navigate to cart page"""
        logger.info("Navigating to cart page")
        self.page.click(self.cart_icon)
        self.page.wait_for_load_state('networkidle')

    def remove_product_from_cart(self, product_name: str):
        """Remove specific product from cart"""
        logger.info(f"Removing product from cart: {product_name}")
        try:
            # Find product in cart and click remove button
            cart_items = self.page.locator(self.cart_item_name)
            for i in range(cart_items.count()):
                if cart_items.nth(i).text_content() == product_name:
                    product_element = cart_items.nth(i)
                    remove_button = product_element.locator("xpath=../../../..").locator(self.remove_button).first()
                    remove_button.click()
                    self.page.wait_for_timeout(500)  # Wait for cart update
                    logger.info(f"Successfully removed {product_name} from cart")
                    return True
            raise Exception(f"Product {product_name} not found in cart")
        except Exception as e:
            logger.error(f"Failed to remove product {product_name}: {str(e)}")
            raise

    def get_cart_products(self) -> list:
        """Get list of products in cart"""
        try:
            products = []
            cart_items = self.page.locator(self.cart_item_name)
            for i in range(cart_items.count()):
                products.append(cart_items.nth(i).text_content())
            return products
        except:
            return []

    def logout(self):
        """Perform logout"""
        logger.info("Performing logout")
        try:
            self.page.click(self.menu_button)
            self.page.wait_for_timeout(1000)  # Wait for menu to open
            self.page.click(self.logout_link)
            self.page.wait_for_load_state('networkidle')
            logger.info("Logout completed successfully")
        except Exception as e:
            logger.error(f"Logout failed: {str(e)}")
            raise

    def is_on_login_page(self) -> bool:
        """Check if user is on login page"""
        try:
            return self.page.locator(self.username_input).is_visible()
        except:
            return False


def test_complete_shopping_flow():
    """Complete test flow: login, add products, remove product, logout"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        sauce_demo = SauceDemoPage(page)
        
        try:
            # Step 1: Navigate to login page
            sauce_demo.navigate_to_login()
            assert sauce_demo.page.locator(sauce_demo.username_input).is_visible()
            logger.info("Successfully navigated to login page")
            
            # Step 2: Login with valid credentials
            sauce_demo.login("standard_user", "secret_sauce")
            assert sauce_demo.is_on_inventory_page()
            logger.info("Successfully logged in")
            
            # Step 3: Add multiple products to cart
            products_to_add = ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt"]
            for product in products_to_add:
                sauce_demo.add_product_to_cart(product)
            
            assert sauce_demo.get_cart_count() == 3
            logger.info("Successfully added 3 products to cart")
            
            # Step 4: Navigate to cart and remove one product
            sauce_demo.navigate_to_cart()
            sauce_demo.remove_product_from_cart("Sauce Labs Bike Light")
            
            # Validate cart state
            assert sauce_demo.get_cart_count() == 2
            cart_products = sauce_demo.get_cart_products()
            assert "Sauce Labs Bike Light" not in cart_products
            assert "Sauce Labs Backpack" in cart_products
            assert "Sauce Labs Bolt T-Shirt" in cart_products
            logger.info("Successfully removed product and validated cart state")
            
            # Step 5: Logout
            sauce_demo.logout()
            assert sauce_demo.is_on_login_page()
            logger.info("Successfully logged out")
            
        except Exception as e:
            logger.error(f"Test failed: {str(e)}")
            raise
        finally:
            browser.close()


def test_invalid_login():
    """Test login with invalid credentials"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        sauce_demo = SauceDemoPage(page)
        
        try:
            sauce_demo.navigate_to_login()
            sauce_demo.login("invalid_user", "wrong_password")
            
            # Verify error message
            error_msg = sauce_demo.get_error_message()
            assert "Username and password do not match" in error_msg
            assert sauce_demo.is_on_login_page()  # Should still be on login page
            logger.info("Invalid login test passed")
            
        except Exception as e:
            logger.error(f"Invalid login test failed: {str(e)}")
            raise
        finally:
            browser.close()


def test_locked_out_user():
    """Test login with locked out user"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        sauce_demo = SauceDemoPage(page)
        
        try:
            sauce_demo.navigate_to_login()
            sauce_demo.login("locked_out_user", "secret_sauce")
            
            # Verify error message
            error_msg = sauce_demo.get_error_message()
            assert "locked out" in error_msg.lower()
            assert sauce_demo.is_on_login_page()
            logger.info("Locked out user test passed")
            
        except Exception as e:
            logger.error(f"Locked out user test failed: {str(e)}")
            raise
        finally:
            browser.close()


if __name__ == "__main__":
    # Run the main test
    test_complete_shopping_flow()
    test_invalid_login()
    test_locked_out_user()
    print("All tests completed successfully!")
