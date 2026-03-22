# tests/test_alerts.py
# ─────────────────────────────────────────────────────────────
# ALERT HANDLING — JavaScript dialog boxes
#
# WHY Alert handling?
# Many web apps use JS alerts for confirmations ("Are you sure you
# want to delete this?"). Selenium cannot click through these with
# a normal .click() — you MUST use the Alert API.
#
# Three types of JS dialogs:
#   alert()    → message only, one "OK" button
#   confirm()  → message + OK + Cancel
#   prompt()   → message + text input + OK + Cancel
#
# Selenium API:
#   driver.switch_to.alert          → get the Alert object
#   alert.accept()                  → click OK
#   alert.dismiss()                 → click Cancel
#   alert.text                      → read the message
#   alert.send_keys("input text")   → type into a prompt
#
# We inject alerts via JavaScript since books.toscrape.com
# doesn't trigger them natively.
# ─────────────────────────────────────────────────────────────

import pytest
from selenium.webdriver.common.by import By
from pages.home_page import HomePage
from utils.logger import get_logger

log = get_logger("test_alerts")


class TestAlertHandling:
    """Tests demonstrating Selenium Alert API for JS dialogs."""

    def test_accept_simple_alert(self, driver):
        """
        Trigger an alert() dialog and accept (click OK).
        After accepting, the alert must be gone and page usable again.
        """
        page = HomePage(driver)
        page.open_homepage()

        driver.execute_script("alert('Test Alert: QA Framework is working!');")

        alert = page.wait.wait_for_alert()
        alert_text = alert.text
        log.info(f"Alert text: {alert_text}")

        assert "QA Framework" in alert_text, f"Unexpected alert text: {alert_text}"

        alert.accept()
        log.info("Alert accepted (clicked OK)")

        # Verify page is usable after dismissing alert
        assert "toscrape" in driver.current_url

    def test_get_alert_text(self, driver):
        """Read the message from an alert without dismissing it first."""
        page = HomePage(driver)
        page.open_homepage()

        expected_message = "Validation Error: Please fill all fields."
        driver.execute_script(f"alert('{expected_message}');")

        alert = page.wait.wait_for_alert()
        actual_text = alert.text
        log.info(f"Alert message: {actual_text}")

        assert actual_text == expected_message
        alert.accept()

    def test_dismiss_confirm_dialog(self, driver):
        """
        Dismiss (Cancel) a confirm() dialog.
        Returns False to the page JS, simulating a user cancelling an action.
        """
        page = HomePage(driver)
        page.open_homepage()

        # Execute confirm and store result in window variable
        driver.execute_script("""
            window._confirmResult = null;
            window._confirmResult = confirm('Delete this item?');
        """)

        alert = page.wait.wait_for_alert()
        log.info(f"Confirm dialog text: {alert.text}")
        alert.dismiss()  # Click Cancel

        result = driver.execute_script("return window._confirmResult;")
        log.info(f"confirm() returned: {result}")
        assert result == False, "Expected False after dismissing confirm dialog."

    def test_accept_confirm_dialog(self, driver):
        """Accept (OK) a confirm() dialog — returns True to the page JS."""
        page = HomePage(driver)
        page.open_homepage()

        driver.execute_script("""
            window._confirmResult = null;
            window._confirmResult = confirm('Proceed with checkout?');
        """)

        alert = page.wait.wait_for_alert()
        alert.accept()

        result = driver.execute_script("return window._confirmResult;")
        assert result == True, "Expected True after accepting confirm dialog."

    def test_type_into_prompt_dialog(self, driver):
        """
        Type text into a prompt() dialog and submit.
        Demonstrates: alert.send_keys() — the most complex alert interaction.
        """
        page = HomePage(driver)
        page.open_homepage()

        driver.execute_script("""
            window._promptResult = null;
            window._promptResult = prompt('Enter your username:');
        """)

        alert = page.wait.wait_for_alert()
        log.info(f"Prompt text: {alert.text}")

        alert.send_keys("aniket_qa_tester")
        alert.accept()

        result = driver.execute_script("return window._promptResult;")
        log.info(f"Prompt returned: {result}")
        assert result == "aniket_qa_tester", f"Unexpected prompt result: {result}"
