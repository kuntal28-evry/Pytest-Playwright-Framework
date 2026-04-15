import pytest
from playwright.sync_api import sync_playwright, Page
from pages.OHRM_login_page import LoginPage
from pages.OHRM_home_page import HomePage


@pytest.fixture(scope="session")
def browser():
    """Create a browser instance for the test session"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    """Create a new page for each test"""
    page = browser.new_page()
    yield page
    page.close()


@pytest.fixture
def logged_in_page(page: Page):
    """Login to the application and return the logged-in page"""
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    login_page = LoginPage(page)
    login_page.login("Admin", "admin123")
    yield page
    # Logout after test
    home_page = HomePage(page)
    home_page.logout()


@pytest.fixture
def login_and_logout(page: Page):
    """Fixture that handles login and logout for parametrized tests"""
    def _login(username: str, password: str):
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        login_page = LoginPage(page)
        login_page.login(username, password)
        return page
    
    yield _login
    
    # Cleanup - go back to login page after test
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
