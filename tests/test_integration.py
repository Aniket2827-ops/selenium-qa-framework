# tests/test_integration.py
# ─────────────────────────────────────────────────────────────
# INTEGRATION TESTS — end-to-end user journeys
#
# WHY Integration Tests?
# Unit tests check individual components in isolation.
# Integration tests verify that MULTIPLE components work TOGETHER
# as a complete user flow — exactly like a real user would use the app.
#
# This is the most important test type for QA engineers because:
# 1. It catches bugs that only appear when features interact
# 2. It validates the full SDLC from a user's perspective
# 3. It's what UAT sign-off is based on
#
# DIFFERENCE from unit tests:
#   Unit:        test_page_title_is_correct()  ← one check, one page
#   Integration: test_browse_to_purchase()     ← full journey, many pages
# ─────────────────────────────────────────────────────────────

import pytest
from selenium.webdriver.common.by import By
from pages.home_page import HomePage
from pages.product_page import ProductPage
from config.config import BASE_URL
from utils.logger import get_logger

log = get_logger("test_integration")


class TestIntegrationFlows:
    """End-to-end integration tests simulating real user journeys."""

    def test_browse_category_and_open_book(self, driver):
        """
        INTEGRATION FLOW 1: Category → Book listing → Product page
        Simulates: User opens site → clicks a genre → opens a book.

        Validates: Navigation works, category filtering works,
        product page loads with correct data.
        """
        log.info("=== FLOW: Browse category → open product ===")

        # Step 1: Open homepage
        page = HomePage(driver)
        page.open_homepage()
        log.info("Step 1: Homepage loaded")

        # Step 2: Click a category
        page.click_category("Mystery")
        log.info("Step 2: Clicked 'Mystery' category")

        # Step 3: Verify URL changed to category page
        page.wait.wait_for_url_contains("mystery")
        assert "mystery" in driver.current_url.lower(), (
            f"Expected 'mystery' in URL, got: {driver.current_url}"
        )
        log.info(f"Step 3: Category URL confirmed: {driver.current_url}")

        # Step 4: Get books listed in this category
        books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
        assert len(books) > 0, "No books found in Mystery category."
        log.info(f"Step 4: Found {len(books)} books in Mystery")

        # Step 5: Click the first book
        first_book_link = books[0].find_element(By.CSS_SELECTOR, "h3 > a")
        book_title = first_book_link.get_attribute("title")
        first_book_link.click()
        log.info(f"Step 5: Opened book: {book_title}")

        # Step 6: Verify product page loaded with correct title
        product = ProductPage(driver)
        page_title = product.get_product_title()
        assert page_title == book_title, (
            f"Product title mismatch. Expected: '{book_title}', Got: '{page_title}'"
        )
        log.info(f"Step 6: Product title verified: {page_title}")

        # Step 7: Verify price is present and formatted correctly
        price = product.get_price()
        assert price.startswith("£"), f"Price format unexpected: {price}"
        log.info(f"Step 7: Price verified: {price}")

        # Step 8: Verify availability shows "In stock"
        availability = product.get_availability()
        assert "In stock" in availability, f"Book not in stock: {availability}"
        log.info(f"Step 8: Availability confirmed: {availability}")

    def test_pagination_navigates_correctly(self, driver):
        """
        INTEGRATION FLOW 2: Homepage → Page 2 → Page 3
        Validates: Pagination links work, page count is consistent.
        """
        log.info("=== FLOW: Pagination navigation ===")

        page = HomePage(driver)
        page.open_homepage()

        # Navigate to page 2
        page.go_to_next_page()
        page.wait.wait_for_url_contains("page-2")
        assert "page-2" in driver.current_url

        books_page2 = page.get_books_on_page()
        assert len(books_page2) == 20, f"Page 2 should have 20 books, got {len(books_page2)}"
        log.info(f"Page 2: {len(books_page2)} books found")

        # Navigate to page 3
        page.go_to_next_page()
        page.wait.wait_for_url_contains("page-3")
        assert "page-3" in driver.current_url
        log.info("Page 3 reached successfully")

    def test_multiple_categories_load_correctly(self, driver):
        """
        INTEGRATION FLOW 3: Validate 3 different categories load without error.
        Regression test — ensures navigation doesn't break across categories.
        """
        log.info("=== FLOW: Multi-category regression ===")

        categories_to_test = ["Mystery", "Romance", "Classics"]
        page = HomePage(driver)

        for category in categories_to_test:
            page.open_homepage()
            page.click_category(category)
            page.wait.wait_for_url_contains(category.lower())
            books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
            assert len(books) > 0, f"No books in category: {category}"
            log.info(f"Category '{category}': {len(books)} books — OK")

    def test_product_page_has_all_required_elements(self, driver):
        """
        INTEGRATION FLOW 4: Verify a product page has all UI elements.
        This is the kind of test that catches half-loaded pages in production.
        """
        log.info("=== FLOW: Product page completeness check ===")

        page = HomePage(driver)
        page.open_homepage()

        # Navigate to first book
        first_book = driver.find_element(By.CSS_SELECTOR, "article.product_pod h3 > a")
        first_book.click()

        product = ProductPage(driver)

        assert product.get_product_title(), "Product title is empty."
        assert product.get_price(), "Product price is empty."
        assert product.get_availability(), "Product availability is empty."

        rating = product.get_rating_class()
        assert rating in ["One", "Two", "Three", "Four", "Five"], (
            f"Rating class unexpected: {rating}"
        )

        log.info(f"Product page complete: title={product.get_product_title()}, "
                 f"price={product.get_price()}, rating={rating}")
