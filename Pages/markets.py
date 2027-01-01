from playwright.sync_api import Page

from Pages.BasePage import BasePage
from TestData.Constants.ServiceUrls import BSE_HOME_URL, BSE_MARKETS_URL


class MarketsPage(BasePage):
    HOME_URL = BSE_HOME_URL
    URL = BSE_MARKETS_URL

    def __init__(self, page: Page):
        super().__init__(page)
        self.markets_tab = page.get_by_role(
            "link", name="Markets", exact=True
        ).first

    def open_home(self):
        self.navigate(self.HOME_URL)

    def click_markets_tab(self):
        self.markets_tab.click()

    def verify_url(self):
        super().verify_url(self.URL)

    def verify_title(self):
        self.verify_bse_title()

    def open_click_and_verify(self):
        self.open_home()
        self.click_markets_tab()
        self.verify_url()
        self.verify_title()