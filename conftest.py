import platform
import shutil
import subprocess

import allure
import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def worker_id(request):
    workerinput = getattr(request.config, "workerinput", {})
    return workerinput.get("workerid", "master")


@pytest.fixture(autouse=True)
def allure_browser_and_os(request):
    callspec = getattr(request.node, "callspec", None)
    browser_name = (
        callspec.params.get("browser_name")
        if callspec is not None
        else request.config.getoption("browser", default=["chromium"])
    )
    if isinstance(browser_name, list):
        browser_name = browser_name[0]
    allure.dynamic.parameter("browser", browser_name or "chromium")
    allure.dynamic.parameter("os", platform.system())


@pytest.fixture(scope="session")
def bse_browser(request, worker_id):
    headed = request.config.getoption("headed", default=False)
    browser_option = request.config.getoption("browser", default=["chromium"])
    browser_name = (
        browser_option[0]
        if isinstance(browser_option, list)
        else browser_option or "chromium"
    )
    playwright = sync_playwright().start()
    browser_type = getattr(playwright, browser_name)
    browser = browser_type.launch(headless=not headed)
    yield browser
    browser.close()
    playwright.stop()


@pytest.fixture
def bse_context(bse_browser):
    context = bse_browser.new_context(viewport={"width": 1440, "height": 900})
    yield context
    context.close()


@pytest.fixture
def bse_page(bse_context):
    page = bse_context.new_page()
    yield page
    page.close()


@pytest.fixture
def page(bse_page):
    return bse_page


def pytest_sessionfinish(session, exitstatus):
    if getattr(session.config, "workerinput", None) is not None:
        return

    if exitstatus != pytest.ExitCode.TESTS_FAILED:
        return

    root = session.config.rootpath
    results_dir = root / "allure-results"
    report_dir = root / "allure-report"

    npx_command = shutil.which("npx")
    if npx_command is None:
        print("Allure report generation skipped: npx was not found.")
        return

    try:
        result = subprocess.run(
            [
                npx_command,
                "allure",
                "generate",
                str(results_dir),
                "-o",
                str(report_dir),
                "--clean",
            ],
            cwd=root,
            check=False,
        )
    except OSError as error:
        print(f"Allure report generation could not start: {error}")
        return

    if result.returncode != 0:
        print(
            "Allure report generation failed. "
            f"See the Allure CLI output above. Results: {results_dir}"
        )
