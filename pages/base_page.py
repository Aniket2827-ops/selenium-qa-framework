# pages/base_page.py
# ─────────────────────────────────────────────────────────────
# WHY PAGE OBJECT MODEL (POM)?
#
# WITHOUT POM:
#   Every test file has: driver.find_element(By.CSS_SELECTOR, ".nav-list a")
#   When the CSS changes, you fix it in 15 test files. Nightmare.
#
# WITH POM:
#   The locator lives in ONE page class. Tests call page.click_nav_link().
#   UI changes? Fix ONE line in the page class. Done.
#
# POM = separation of concerns. Test logic in tests, UI logic in pages.
# This is the single most important design pattern in test automation.
# ─────────────────────────────────────────────────────────────

from selenium.webdriver.common.by import By
from utils.wait_helper import WaitHelper
from utils.logger import get_logger


class BasePage:
    """
    Parent class for all page objects.
    Contains common WebDriver methods used by every page.
    All page classes inherit from this.
    """

    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitHelper(driver)
        self.log = get_logger(self.__class__.__name__)

    def open(self, url: str):
        self.log.info(f"Navigating to: {url}")
        self.driver.get(url)

    def get_title(self) -> str:
        return self.driver.title

    def get_current_url(self) -> str:
        return self.driver.current_url

    def find_element(self, locator):
        return self.wait.wait_for_element_visible(locator)

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator):
        element = self.wait.wait_for_element_clickable(locator)
        self.log.debug(f"Clicking element: {locator}")
        element.click()

    def type_text(self, locator, text: str):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator) -> str:
        return self.find_element(locator).text

    def is_element_visible(self, locator) -> bool:
        try:
            return self.find_element(locator).is_displayed()
        except Exception:
            return False

    def take_screenshot(self, filename: str):
        """Saves a screenshot to reports/ — called on test failure."""
        import os
        os.makedirs("reports/screenshots", exist_ok=True)
        path = f"reports/screenshots/{filename}.png"
        self.driver.save_screenshot(path)
        self.log.info(f"Screenshot saved: {path}")
        return path
