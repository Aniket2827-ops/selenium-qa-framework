# tests/test_select.py
# ─────────────────────────────────────────────────────────────
# SELECT CLASS — for HTML <select> dropdown elements
#
# WHY Select Class?
# A raw .click() on a <select> dropdown doesn't work reliably.
# Selenium provides the Select class which understands <option>
# elements and lets you select by:
#   - select_by_visible_text("Mystery")   ← what the user sees
#   - select_by_value("mystery_10")       ← the HTML value attribute
#   - select_by_index(3)                  ← position (0-based)
#
# INTERVIEW TIP: Know all 3 selection methods and when to use each.
# Also know: get_options(), get_all_selected_options(), deselect_all()
#
# NOTE: Books to Scrape does not have a native <select> dropdown,
# so we inject a test one via JavaScript to demonstrate the API fully.
# This is a valid real-world technique — teams often test dropdowns
# in staging environments built this way.
# ─────────────────────────────────────────────────────────────

import pytest
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
from pages.home_page import HomePage
from utils.logger import get_logger

log = get_logger("test_select")


def inject_dropdown(driver):
    """
    Injects a <select> dropdown into the page via JavaScript.
    This lets us fully demonstrate the Select class API.
    Returns the injected element.
    """
    driver.execute_script("""
        var select = document.createElement('select');
        select.id = 'genre-select';
        select.innerHTML = `
            <option value="">-- Choose a Genre --</option>
            <option value="mystery">Mystery</option>
            <option value="romance">Romance</option>
            <option value="sci_fi">Science Fiction</option>
            <option value="horror">Horror</option>
            <option value="classics">Classics</option>
        `;
        document.body.insertBefore(select, document.body.firstChild);
    """)
    return driver.find_element(By.ID, "genre-select")


class TestSelectClass:
    """Tests demonstrating Selenium's Select class for <select> dropdowns."""

    def test_select_by_visible_text(self, driver):
        """
        Select an option by its visible label — the text the user sees.
        Most readable and stable method for known, fixed option labels.
        """
        page = HomePage(driver)
        page.open_homepage()

        dropdown_el = inject_dropdown(driver)
        select = Select(dropdown_el)

        select.select_by_visible_text("Mystery")
        selected = select.first_selected_option
        log.info(f"Selected by text: {selected.text}")
        assert selected.text == "Mystery"

    def test_select_by_value(self, driver):
        """
        Select by the HTML 'value' attribute.
        Use when label text might change but value attribute is stable.
        """
        page = HomePage(driver)
        page.open_homepage()

        dropdown_el = inject_dropdown(driver)
        select = Select(dropdown_el)

        select.select_by_value("sci_fi")
        selected = select.first_selected_option
        log.info(f"Selected by value: {selected.get_attribute('value')}")
        assert selected.get_attribute("value") == "sci_fi"

    def test_select_by_index(self, driver):
        """
        Select by position (0-based index).
        Use when options are dynamic and neither text nor value is stable.
        Index 0 = first option (usually placeholder), 1 = first real option.
        """
        page = HomePage(driver)
        page.open_homepage()

        dropdown_el = inject_dropdown(driver)
        select = Select(dropdown_el)

        select.select_by_index(2)  # "Romance" is at index 2
        selected = select.first_selected_option
        log.info(f"Selected by index 2: {selected.text}")
        assert selected.text == "Romance"

    def test_get_all_options(self, driver):
        """
        Retrieve ALL available options from a dropdown.
        Useful for validating that a dropdown contains expected choices.
        """
        page = HomePage(driver)
        page.open_homepage()

        dropdown_el = inject_dropdown(driver)
        select = Select(dropdown_el)

        all_options = [opt.text for opt in select.options]
        log.info(f"All dropdown options: {all_options}")

        assert "Mystery" in all_options
        assert "Horror" in all_options
        assert len(all_options) == 6  # placeholder + 5 genres

    def test_default_selection_is_placeholder(self, driver):
        """Verify the default selected option is the placeholder."""
        page = HomePage(driver)
        page.open_homepage()

        dropdown_el = inject_dropdown(driver)
        select = Select(dropdown_el)

        default = select.first_selected_option
        log.info(f"Default selection: '{default.text}'")
        assert default.text == "-- Choose a Genre --"
