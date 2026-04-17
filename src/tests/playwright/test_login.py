import logging
import pytest
from playwright.sync_api import sync_playwright
from page_objects import LoginPage, InventoryPage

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

class TestLogin:

    def test_standard_user_login(self, page):
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login("standard_user", "secret_sauce")
        assert InventoryPage(page).is_visible()
        logger.info("Standard user login test passed")

    def test_locked_out_user_login(self, page):
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login("locked_out_user", "secret_sauce")
        assert "Epic sadface: Sorry, this user has been locked out." in login_page.get_error_message()
        logger.info("Locked out user login test passed")

    def test_invalid_credentials_login(self, page):
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login("invalid_user", "invalid_password")
        assert "Epic sadface: Username and password do not match any user in this service" in login_page.get_error_message()
        logger.info("Invalid credentials login test passed")

    def test_problem_user_login(self, page):
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login("problem_user", "secret_sauce")
        assert InventoryPage(page).is_visible()
        logger.info("Problem user login test passed")

    def test_empty_credentials_login(self, page):
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login("", "")
        assert "Epic sadface: Username is required" in login_page.get_error_message()
        logger.info("Empty credentials login test passed")

    def test_special_characters_login(self, page):
        login_page = LoginPage(page)
        login_page.navigate()
        login_page.login("user@123", "password!@#")
        assert "Epic sadface: Username and password do not match any user in this service" in login_page.get_error_message()
        logger.info("Special characters login test passed")

if __name__ == '__main__':
    pytest.main([__file__, '-v'])