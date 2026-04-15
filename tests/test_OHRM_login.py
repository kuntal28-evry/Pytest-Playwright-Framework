import re 
from playwright.sync_api import Page, expect
from pages.OHRM_login_page import LoginPage
from pages.OHRM_home_page import HomePage

def test_OHRM_login(page : Page) -> None:
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    expect(page.get_by_role("heading", name="Login")).to_be_visible()
    login_page = LoginPage(page)
    login_page.login("Admin", "admin123")
    home_page = HomePage(page)
    home_page.logout()
    
    
    # pytest .\tests\test_OHRM_login.py