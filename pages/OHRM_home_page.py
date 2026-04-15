from playwright.sync_api import Page

class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.admin_menu = page.locator('i.oxd-icon.bi-caret-down-fill.oxd-userdropdown-icon')
        self.logout_menu = page.get_by_role("menuitem", name="Logout")

    def logout(self):
        self.admin_menu.click()
        self.logout_menu.click()