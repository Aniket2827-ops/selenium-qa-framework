# tests/test_homepage.py
# ─────────────────────────────────────────────────────────────
# UNIT TESTS for the Homepage
# These are fast, isolated checks — each test verifies ONE thing.
# This is what "unit testing" means in a QA/SDET context:
# small, focused, fast tests that validate individual components.
# ─────────────────────────────────────────────────────────────

import pytest
from selenium.webdriver.common.by import By
from pages.home_page import HomePage
from config.config import BASE_URL, EXPECTED_TITLE
from utils.logger import get_logger

log = get_logger("test_homepage")


class TestHomePage:
    """Unit tests for the Books to Scrape homepage."""

    def test_page_title_is_correct(self, driver):
        """Verify the browser tab title matches expected value."""
        page = HomePage(driver)
        page.open_homepage()
        actual_title = page.get_title()
        log.info(f"Page title: {actual_title}")
        assert EXPECTED_TITLE in actual_title, (
            f"Expected title to contain '{EXPECTED_TITLE}', got '{actual_title}'"
        )

    def test_page_url_is_correct(self, driver):
        """Verify the URL after navigation is correct."""
        page = HomePage(driver)
        page.open_homepage()
        assert driver.current_url == BASE_URL + "/"  or driver.current_url == BASE_URL, (
            f"Unexpected URL: {driver.current_url}"
        )

    def test_books_are_displayed(self, driver):
        """Verify that book items are rendered on the page."""
        page = HomePage(driver)
        page.open_homepage()
        books = page.get_books_on_page()
        log.info(f"Books found on homepage: {len(books)}")
        assert len(books) > 0, "No books found on homepage — something is broken."

    def test_twenty_books_per_page(self, driver):
        """Books to Scrape always shows 20 books per page — validate pagination."""
        page = HomePage(driver)
        page.open_homepage()
        books = page.get_books_on_page()
        assert len(books) == 20, f"Expected 20 books, found {len(books)}"

    def test_category_navigation_present(self, driver):
        """Verify side navigation shows genre categories."""
        page = HomePage(driver)
        page.open_homepage()
        categories = page.get_category_names()
        log.info(f"Categories found: {categories}")
        assert len(categories) > 0, "No categories found in navigation."
        assert "Mystery" in categories or "mystery" in [c.lower() for c in categories], (
            "Expected 'Mystery' genre in category list."
        )

    def test_logo_is_visible(self, driver):
        """Verify site header title link is present."""
        page = HomePage(driver)
        page.open_homepage()
    # Use the page title text link — confirmed exists on the site
        assert page.is_element_visible((By.PARTIAL_LINK_TEXT, "Books to Scrape")), "Site header not visible."