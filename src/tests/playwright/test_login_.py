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


class TestLogin:
    @pytest.fixture(autouse=True)
    def login_page(self, page):
        login_page = LoginPage(page)
        login_page.navigate()
        yield login_page

    def test_successful_login_with_standard_user(self, login_page):
        login_page.login("standard_user", "secret_sauce")
        assert InventoryPage(login_page.page).is_visible()

    def test_unsuccessful_login_with_locked_out_user(self, login_page):
        login_page.login("locked_out_user", "secret_sauce")
        error_message = login_page.get_error_message()
        assert "locked out" in error_message.lower()

    def test_unsuccessful_login_with_problem_user(self, login_page):
        login_page.login("problem_user", "secret_sauce")
        error_message = login_page.get_error_message()
        assert "problem with user account" in error_message.lower()

    def test_edge_case_login_with_invalid_username(self, login_page):
        login_page.login("invalid_user", "secret_sauce")
        error_message = login_page.get_error_message()
        assert "user name" in error_message.lower()

    def test_edge_case_login_with_invalid_password(self, login_page):
        login_page.login("standard_user", "invalid_pass")
        error_message = login_page.get_error_message()
        assert "password" in error_message.lower()

    @pytest.mark.parametrize("username, password, result", [
        ("standard_user", "secret_sauce", "be redirected to the product page"),
        ("locked_out_user", "secret_sauce", "see an error message"),
        ("problem_user", "secret_sauce", "see an error message"),
        ("invalid_user", "invalid_pass", "see an error message")
    ])
    def test_boundary_test_with_different_user_types(self, login_page, username, password, result):
        login_page.login(username, password)
        if "redirected" in result:
            assert InventoryPage(login_page.page).is_visible()
        else:
            error_message = login_page.get_error_message()
            assert result.lower() in error_message.lower()


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
```