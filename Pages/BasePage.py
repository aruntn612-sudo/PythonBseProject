import re

from playwright.sync_api import Locator, Page, expect


class BasePage:
    BSE_TITLE_PATTERN = re.compile(
        r"^LIVE Stock/Share Market\s*\|\s*"
        r"Indian Stock/Share Market LIVE\s*\|\s*"
        r"BSE SENSEX\s*\|\s*"
        r"BSE \(formerly Bombay Stock\s+Exchange\)$"
    )

    def __init__(self, page: Page):
        self.page = page

    def navigate(self, url: str):
        self.page.goto(url, wait_until="domcontentloaded")

    def get_title(self) -> str:
        return self.page.title()

    def verify_title(self, expected_title: str | re.Pattern[str]):
        expect(self.page).to_have_title(expected_title)

    def verify_bse_title(self):
        expect(self.page).to_have_title(self.BSE_TITLE_PATTERN)

    def verify_url(self, expected_url: str):
        expect(self.page).to_have_url(expected_url)

    def click_and_wait_for_navigation(self, locator: Locator):
        with self.page.expect_navigation():
            locator.click()

    def wait_for_toast_message(self, expected_text: str):
        toast = self.page.locator(".toast-notification")
        expect(toast).to_contain_text(expected_text)

    def take_screenshot(self, filename: str):
        self.page.screenshot(path=f"screenshots/{filename}.png", full_page=True)
