import pytest
from playwright.sync_api import Page

from Pages.AboutBsepage import AboutBsePage
from Pages.BseHomePage import BseHomePage
from Pages.markets import MarketsPage
from Pages.Investor_RelationsPage import Investor_RelationsPage


@pytest.mark.smoke
def test_bse_home_page_loads_and_title_is_verified(page: Page):
    BseHomePage(page).load_and_verify_title()

@pytest.mark.smoke
def test_investor_relations_page(page: Page):
    Investor_RelationsPage(page).load_and_verify_title()

@pytest.mark.regression
def test_about_bse_company_overview_page(page: Page):
    AboutBsePage(page).open_click_and_verify()


@pytest.mark.regression
def test_markets_page(page: Page):
    MarketsPage(page).open_click_and_verify()

@pytest.mark.smoke
def test_bse_sensex(page: Page):
    BseHomePage(page).verify_bse_sensex_increase_or_decrease_value_with_percentage()
