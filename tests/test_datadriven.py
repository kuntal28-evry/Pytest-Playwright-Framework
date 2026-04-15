from playwright.sync_api import Page, expect
import pytest


@pytest.mark.parametrize("username,password",
                         [("Admin", "admin123"), 
                          ("admin", "admin123"),
                          ("Admin", "admin")])
def test_example(page: Page, login_and_logout, username, password) -> None:
    login_and_logout(username, password)
   
#pytest .\tests\test_datadriven.py
#(its using fixture from confest.py)    