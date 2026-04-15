import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    expect(page.get_by_role("heading", name="Login")).to_be_visible()
    page.get_by_role("textbox", name="Username").click()
    page.get_by_role("textbox", name="Username").press("CapsLock")
    page.get_by_role("textbox", name="Username").fill("A")
    page.get_by_role("textbox", name="Username").press("CapsLock")
    page.get_by_role("textbox", name="Username").fill("Admin")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill("admin123")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("listitem").filter(has_text="Ad min").locator("i").click()
    page.get_by_role("menuitem", name="Logout").click()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")



#playwright codegen https://opensource-demo.orangehrmlive.com/web/index.php/auth/login --target python -o my_test_script.py
#pytest .\tests\test_rec_1.py