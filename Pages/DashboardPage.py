from playwright.sync_api import Page, expect
from Pages.BasePage import BasePage

class DashboardPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.welcome_header = page.get_by_role("heading", level=1)
        self.logout_button = page.get_by_role("button", name="Logout")

    def verify_loaded(self):
        expect(self.welcome_header).to_be_visible()
