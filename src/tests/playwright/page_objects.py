"""
Page Object Model for SauceDemo Application
"""
import logging
from playwright.sync_api import Page, expect

logger = logging.getLogger(__name__)

class LoginPage:
    """Page Object for Login functionality"""
    
    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://www.saucedemo.com"
        
        # Selectors
        self.username_input = "#user-name"
        self.password_input = "#password"
        self.login_button = "#login-button"
        self.error_message = "[data-test='error']"
        
    def navigate(self):
        """Navigate to login page"""
        logger.info("Navigating to SauceDemo login page")
        self.page.goto(self.base_url, timeout=60000)
        self.page.wait_for_load_state('networkidle', timeout=60000)
        
    def login(self, username: str, password: str):
        """Perform login with given credentials"""
        logger.info(f"Attempting login with username: {username}")
        try:
            self.page.fill(self.username_input, username)
            self.page.fill(self.password_input, password)
            self.page.click(self.login_button)
            # Wait for navigation to complete
            self.page.wait_for_load_state('load', timeout=5000)
            self.page.wait_for_load_state('networkidle', timeout=5000)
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
    
    def is_visible(self) -> bool:
        """Check if login page is visible"""
        try:
            return self.page.locator(self.login_button).is_visible()
        except:
            return False

class InventoryPage:
    """Page Object for Inventory/Products page"""
    
    def __init__(self, page: Page):
        self.page = page
        
        # Selectors
        self.inventory_container = ".inventory_list"
        self.product_title = ".inventory_item_name"
        self.add_to_cart_button = "button[data-test^='add-to-cart-']"
        self.remove_button = "button[data-test^='remove-']"
        self.cart_badge = ".shopping_cart_badge"
        self.cart_icon = ".shopping_cart_link"
        self.menu_button = "#react-burger-menu-btn"
        self.logout_link = "#logout_sidebar_link"
        
    def is_visible(self) -> bool:
        """Check if inventory page is visible"""
        try:
            return self.page.locator(self.inventory_container).is_visible()
        except:
            return False
            
    def add_product_to_cart(self, product_name: str):
        """Add specific product to cart"""
        logger.info(f"Adding product to cart: {product_name}")
        try:
            products = self.page.locator(self.product_title)
            for i in range(products.count()):
                if products.nth(i).text_content() == product_name:
                    product_element = products.nth(i)
                    # Find the parent inventory item and then the add button
                    inventory_item = product_element.locator("xpath=ancestor::div[contains(@class, 'inventory_item')]")
                    add_button = inventory_item.locator(self.add_to_cart_button).first
                    add_button.click()
                    self.page.wait_for_timeout(500)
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
        
    def logout(self):
        """Perform logout"""
        logger.info("Performing logout")
        try:
            self.page.click(self.menu_button)
            self.page.wait_for_timeout(1000)
            self.page.click(self.logout_link)
            self.page.wait_for_load_state('load', timeout=5000)
            self.page.wait_for_load_state('networkidle', timeout=5000)
            logger.info("Logout completed successfully")
        except Exception as e:
            logger.error(f"Logout failed: {str(e)}")
            raise

class CartPage:
    """Page Object for Shopping Cart page"""
    
    def __init__(self, page: Page):
        self.page = page
        
        # Selectors
        self.cart_item = ".cart_item"
        self.cart_item_name = ".inventory_item_name"
        self.remove_button = "button[data-test^='remove-']"
        self.continue_shopping_button = "#continue-shopping"
        self.checkout_button = "#checkout"
        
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
            
    def remove_product_from_cart(self, product_name: str):
        """Remove specific product from cart"""
        logger.info(f"Removing product from cart: {product_name}")
        try:
            cart_items = self.page.locator(self.cart_item_name)
            for i in range(cart_items.count()):
                if cart_items.nth(i).text_content() == product_name:
                    product_element = cart_items.nth(i)
                    # Find the parent cart item and then the remove button
                    cart_item = product_element.locator("xpath=ancestor::div[contains(@class, 'cart_item')]")
                    remove_button = cart_item.locator(self.remove_button).first
                    remove_button.click()
                    self.page.wait_for_timeout(500)
                    logger.info(f"Successfully removed {product_name} from cart")
                    return True
            raise Exception(f"Product {product_name} not found in cart")
        except Exception as e:
            logger.error(f"Failed to remove product {product_name}: {str(e)}")
            raise
    
    def continue_shopping(self):
        """Continue shopping from cart"""
        logger.info("Clicking continue shopping")
        try:
            self.page.click(self.continue_shopping_button)
            self.page.wait_for_load_state('networkidle')
            logger.info("Successfully continued shopping")
        except Exception as e:
            logger.error(f"Failed to continue shopping: {str(e)}")
            raise
    
    def proceed_to_checkout(self):
        """Proceed to checkout"""
        logger.info("Proceeding to checkout")
        try:
            self.page.click(self.checkout_button)
            self.page.wait_for_load_state('networkidle')
            logger.info("Successfully proceeded to checkout")
        except Exception as e:
            logger.error(f"Failed to proceed to checkout: {str(e)}")
            raise
