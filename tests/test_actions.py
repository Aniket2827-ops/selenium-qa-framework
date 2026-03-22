# tests/test_actions.py
# ─────────────────────────────────────────────────────────────
# ACTIONS CLASS — the most asked-about WebDriver API in interviews
#
# WHY Actions Class?
# Some UI interactions can't be done with .click() alone:
#   - Hover over a menu to reveal a dropdown
#   - Drag and drop an element
#   - Right-click (context menu)
#   - Hold Shift and click (multi-select)
#   - Keyboard shortcuts (Ctrl+A, Ctrl+C)
#
# The Actions class chains these operations together and executes
# them in one atomic "perform()" call — exactly like a real user.
#
# INTERVIEW TIP: Know the difference between:
#   ActionChains(driver).move_to_element(el).click().perform()  ← Actions
#   driver.find_element(...).click()                            ← Simple click
# ─────────────────────────────────────────────────────────────

import pytest
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from pages.home_page import HomePage
from config.config import BASE_URL
from utils.logger import get_logger

log = get_logger("test_actions")


class TestActionsClass:
    """Tests demonstrating Selenium Actions Class (ActionChains)."""

    def test_hover_over_category_link(self, driver):
        """
        HOVER: Move mouse over a category link without clicking.
        Demonstrates: ActionChains.move_to_element().perform()
        Real use case: mega-menus, tooltips, hover-reveal dropdowns.
        """
        page = HomePage(driver)
        page.open_homepage()

        category_links = driver.find_elements(By.CSS_SELECTOR, "div.side_categories ul li a")
        assert len(category_links) > 0, "No category links found to hover."

        target = category_links[1]  # First sub-category (index 0 is "Books")
        log.info(f"Hovering over: {target.text.strip()}")

        actions = ActionChains(driver)
        actions.move_to_element(target).perform()

        # After hover the element should still be visible (not hidden)
        assert target.is_displayed(), "Element disappeared after hover — unexpected."

    def test_keyboard_scroll_with_actions(self, driver):
        """
        KEYBOARD: Send PAGE_DOWN key to scroll down the page.
        Demonstrates: ActionChains.send_keys(Keys.PAGE_DOWN).perform()
        Real use case: lazy-loaded content, infinite scroll testing.
        """
        page = HomePage(driver)
        page.open_homepage()

        # Get initial Y scroll position
        y_before = driver.execute_script("return window.scrollY")

        actions = ActionChains(driver)
        actions.send_keys(Keys.PAGE_DOWN).perform()

        y_after = driver.execute_script("return window.scrollY")
        log.info(f"Scroll position before: {y_before}, after: {y_after}")

        assert y_after > y_before, "Page did not scroll down after PAGE_DOWN key."

    def test_click_with_offset(self, driver):
        """
        CLICK WITH OFFSET: Click at a specific pixel coordinate
        relative to an element (not its centre).
        Demonstrates: move_to_element_with_offset().click().perform()
        Real use case: canvas elements, image maps, sliders.
        """
        page = HomePage(driver)
        page.open_homepage()

        logo = driver.find_element(By.CSS_SELECTOR, "a.navbar-brand")
        actions = ActionChains(driver)
        actions.move_to_element_with_offset(logo, 5, 5).click().perform()

        # After clicking the logo we should still be on the site
        assert "toscrape" in driver.current_url, "Unexpected URL after offset click."

    def test_double_click_on_book_title(self, driver):
        """
        DOUBLE CLICK: Simulates double-clicking on an element.
        Demonstrates: ActionChains.double_click(element).perform()
        Real use case: inline editing, activating items in data grids.
        """
        page = HomePage(driver)
        page.open_homepage()

        first_book = driver.find_element(By.CSS_SELECTOR, "article.product_pod h3 > a")
        log.info(f"Double-clicking on: {first_book.get_attribute('title')}")

        actions = ActionChains(driver)
        actions.double_click(first_book).perform()

        # Double-clicking an anchor still navigates (same as single click here)
        page.wait.wait_for_url_contains("catalogue")
        assert "catalogue" in driver.current_url

    def test_chain_multiple_actions(self, driver):
        """
        CHAINING: Chain hover → pause → click in one sequence.
        This shows understanding of how ActionChains works as a queue.
        All actions are stored, then executed together with perform().
        """
        page = HomePage(driver)
        page.open_homepage()

        from selenium.webdriver.common.by import By
        import time

        next_btn = driver.find_elements(By.CSS_SELECTOR, "li.next > a")
        if not next_btn:
            pytest.skip("No next page button on this run.")

        actions = ActionChains(driver)
        (actions
            .move_to_element(next_btn[0])   # Step 1: hover
            .pause(0.5)                      # Step 2: wait 500ms (simulates human)
            .click()                         # Step 3: click
            .perform())                      # Execute all 3 steps

        page.wait.wait_for_url_contains("page-2")
        assert "page-2" in driver.current_url, "Did not navigate to page 2."
