# conftest.py
# ─────────────────────────────────────────────────────────────
# WHY conftest.py?
# Pytest automatically loads this file before running any tests.
# We define fixtures here — reusable setup/teardown blocks.
#
# WHY FIXTURES instead of setUp/tearDown (like unittest)?
# Fixtures are more flexible: scope="function" (per test),
# scope="class", scope="module", or scope="session" (once total).
# A single fixture can serve dozens of tests with zero repetition.
# ─────────────────────────────────────────────────────────────

import pytest
from utils.driver_factory import DriverFactory
from utils.logger import get_logger

log = get_logger("conftest")


@pytest.fixture(scope="function")
def driver():
    """
    Provides a fresh browser driver for each test function.
    SETUP: opens browser
    YIELD: hands driver to the test
    TEARDOWN: quits browser (runs even if test fails)

    scope="function" means each test gets its own clean browser.
    Change to scope="class" to share one browser across a test class.
    """
    log.info("=" * 60)
    log.info("SETUP: Starting browser")
    web_driver = DriverFactory.get_driver()

    yield web_driver  # <-- test runs here

    log.info("TEARDOWN: Quitting browser")
    web_driver.quit()
    log.info("=" * 60)


@pytest.fixture(scope="function", autouse=True)
def screenshot_on_failure(request, driver):
    """
    Automatically takes a screenshot when any test FAILS.
    autouse=True means it runs for every test without being called explicitly.
    This is essential for CI debugging — you get visual proof of failures.
    """
    yield  # test runs here

    if request.node.rep_call.failed:
        test_name = request.node.name
        log.error(f"Test FAILED: {test_name} — capturing screenshot")
        from pages.base_page import BasePage
        BasePage(driver).take_screenshot(test_name)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook that captures test result — needed for screenshot_on_failure fixture."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
