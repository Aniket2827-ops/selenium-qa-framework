# utils/wait_helper.py
# ─────────────────────────────────────────────────────────────
# WHY EXPLICIT WAITS (not time.sleep)?
#
# time.sleep(3) always waits the full 3 seconds — even if the
# element appeared in 0.5 seconds. This makes tests SLOW and FLAKY.
#
# WebDriverWait polls the DOM every 500ms and returns AS SOON AS
# the condition is met. Tests run faster and are far more reliable.
#
# Rule: NEVER use time.sleep() in production test code.
# ─────────────────────────────────────────────────────────────

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from config.config import EXPLICIT_WAIT


class WaitHelper:
    """
    Wraps Selenium's WebDriverWait with clean, reusable methods.
    All tests should use these instead of raw WebDriverWait calls.
    """

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)

    def wait_for_element_visible(self, locator):
        """Wait until element is present AND visible on the page."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_element_clickable(self, locator):
        """Wait until element is visible AND enabled (safe to click)."""
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_for_text_in_element(self, locator, text):
        """Wait until a specific text appears inside an element."""
        return self.wait.until(EC.text_to_be_present_in_element(locator, text))

    def wait_for_title_contains(self, partial_title):
        """Wait until the page title contains the expected string."""
        return self.wait.until(EC.title_contains(partial_title))

    def wait_for_url_contains(self, partial_url):
        """Wait until the current URL contains the expected string."""
        return self.wait.until(EC.url_contains(partial_url))

    def wait_for_alert(self):
        """Wait until a JavaScript alert dialog is present."""
        return self.wait.until(EC.alert_is_present())

    def wait_for_element_invisible(self, locator):
        """Wait until a loading spinner / overlay disappears."""
        return self.wait.until(EC.invisibility_of_element_located(locator))
