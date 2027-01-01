from playwright.sync_api import Page

from Pages.BasePage import BasePage
from TestData.Constants.ServiceUrls import BSE_HOME_URL, BSE_INVESTOR_RELATIONS_URL

class Investor_RelationsPage(BasePage):
    URL = BSE_INVESTOR_RELATIONS_URL
    def __init__(self, page: Page):
        super().__init__(page)

    def open(self):
        self.navigate(self.URL)

    def verify_title(self):
        self.verify_bse_title()

    def load_and_verify_title(self):
        self.open()
        self.verify_title()