import re

from playwright.sync_api import Page, expect

from Pages.BasePage import BasePage
from TestData.Constants.ServiceUrls import (
    BSE_ABOUT_COMPANY_OVERVIEW_PATH,
    BSE_ABOUT_COMPANY_OVERVIEW_URL,
    BSE_HOME_URL,
)


class AboutBsePage(BasePage):
    HOME_URL = BSE_HOME_URL
    URL = BSE_ABOUT_COMPANY_OVERVIEW_URL
    EXPECTED_TITLE = "Company Overview"
    def __init__(self, page: Page):
        super().__init__(page)
        self.about_bse_tab = page.get_by_role(
            "link", name=re.compile("About BSE", re.IGNORECASE), exact=True
        ).first
        self.company_overview_link = page.get_by_role(
            "link", name="Company Overview", exact=True
        )

    def open_home(self):
        self.navigate(self.HOME_URL)

    def click_about_bse(self):
        href = self.about_bse_tab.get_attribute("href")
        self.about_bse_tab.click()

        if href and BSE_ABOUT_COMPANY_OVERVIEW_PATH in href:
            return

        expect(self.company_overview_link).to_be_visible()
        self.company_overview_link.click()

    def verify_url(self):
        super().verify_url(self.URL)

    def verify_title(self):
        super().verify_title(self.EXPECTED_TITLE)

    def open_click_and_verify(self):
        self.open_home()
        self.click_about_bse()
        self.verify_url()
        self.verify_title()