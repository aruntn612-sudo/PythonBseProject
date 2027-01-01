import re

from playwright.sync_api import Page, expect

from Pages.BasePage import BasePage
from TestData.Constants.ServiceUrls import (
    BSE_HOME_URL,
    BSE_SENSEX_URL,
)


class BseHomePage(BasePage):
    URL = BSE_HOME_URL

    def __init__(self, page: Page):
        super().__init__(page)
        self.bse_sensex_link = page.get_by_role(
            "link", name="BSE SENSEX", exact=False
        ).first
        primary_previous_close = (
            self.page.locator("label")
            .filter(
                has_text=re.compile(
                    r"(?:previous\s*close|prev\.?\s*close)",
                    re.IGNORECASE,
                )
            )
            .locator("xpath=following-sibling::span")
        )
        legacy_previous_close = self.page.locator(
            "xpath=/html/body/app-root/main/app-sensex/"
            "div[1]/div/div[3]/div[1]/span[2]"
        )
        self.previous_closed_value = (
            primary_previous_close.or_(legacy_previous_close)
            .filter(has_text=re.compile(r"\d"))
            .filter(visible=True)
            .first
        )

    def open(self):
        self.navigate(self.URL)

    def verify_title(self):
        self.verify_bse_title()

    def load_and_verify_title(self):
        self.open()
        self.verify_title()

    def verify_bse_sensex(self):
        self.open()
        self.bse_sensex_link.click()
        expect(self.page).to_have_url(BSE_SENSEX_URL)

    def verify_bse_sensex_increase_or_decrease_value_with_percentage(self):
        self.open()
        current_snapshot = self.bse_sensex_link.aria_snapshot()
        current_match = re.search(
            r"BSE SENSEX\s*([0-9][0-9,.]*)",
            current_snapshot,
            re.IGNORECASE,
        )
        if current_match is None:
            raise AssertionError(
                "Could not find the current Sensex value in the accessible "
                f"link name: {current_snapshot}"
            )
        current_text = current_match.group(1)
        current_value = self._parse_number(current_text)

        self.bse_sensex_link.click()
        expect(self.page).to_have_url(BSE_SENSEX_URL)
        expect(self.previous_closed_value).to_be_visible(timeout=30000)
        previous_closed_text = self.previous_closed_value.inner_text()
        previous_closed_value = self._parse_number(previous_closed_text)
        print(f"Current Sensex Value: {current_value}, Previous Closed Value: {previous_closed_value}")

        assert current_value != previous_closed_value, (
            "Current Sensex value should differ from Previous Closed value. "
            f"Current: {current_text}, Previous Closed: {previous_closed_text}"
        )

    @staticmethod
    def _parse_number(text: str) -> float:
        number = re.sub(r"[^\d.-]", "", text)
        if not number:
            raise AssertionError(f"Could not parse numeric value from: {text}")
        return float(number)