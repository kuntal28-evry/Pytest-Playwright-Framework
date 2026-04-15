import re
from playwright.sync_api import Page, expect
import pytest
import csv

def get_csv_data()-> list:
    data = []
    with open("./Data/test_data.csv", newline='') as CSVfile:
        csv_reader = csv.reader(CSVfile)
        next(csv_reader)  # Skip header row
        for row in csv_reader:
            username, password = row
            data.append((username.strip(), password.strip()))
    return data
@pytest.mark.parametrize("username,password", get_csv_data())
def test_example(page: Page, username, password) -> None:
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    expect(page.get_by_role("heading", name="Login")).to_be_visible()
    page.get_by_role("textbox", name="Username").click()
    page.get_by_role("textbox", name="Username").fill(username)
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Login").click()
    page.locator('i.oxd-icon.bi-caret-down-fill.oxd-userdropdown-icon').click()
    page.get_by_role("menuitem", name="Logout").click()
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
