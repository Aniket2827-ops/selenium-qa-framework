# pages/home_page.py
# ─────────────────────────────────────────────────────────────
# WHY ARE LOCATORS DEFINED AS CLASS-LEVEL TUPLES?
# (By.CSS_SELECTOR, ".nav-list") is a tuple — a "locator strategy".
# Storing them as constants at the top of the class means:
#   1. Easy to update when UI changes
#   2. Self-documenting (name tells you WHAT it is)
#   3. Reusable across multiple methods in the same class
# ─────────────────────────────────────────────────────────────

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from config.config import BASE_URL


class HomePage(BasePage):
    """Page Object for http://books.toscrape.com"""

    # ── Locators ────────────────────────────────────────────
    LOGO            = (By.CSS_SELECTOR, "a.navbar-brand")
    NAV_CATEGORIES  = (By.CSS_SELECTOR, "ul.nav.nav-list > li > ul > li > a")
    BOOKS_LIST      = (By.CSS_SELECTOR, "article.product_pod")
    NEXT_BUTTON     = (By.CSS_SELECTOR, "li.next > a")
    CATEGORY_LINKS  = (By.CSS_SELECTOR, "div.side_categories ul li a")

    # ── Actions ─────────────────────────────────────────────
    def open_homepage(self):
        self.open(BASE_URL)
        return self

    def get_all_book_titles(self) -> list:
        books = self.find_elements(self.BOOKS_LIST)
        return [b.find_element(By.CSS_SELECTOR, "h3 > a").get_attribute("title") for b in books]

    def get_books_on_page(self) -> list:
        return self.find_elements(self.BOOKS_LIST)

    def go_to_next_page(self):
        self.click(self.NEXT_BUTTON)

    def get_category_names(self) -> list:
        links = self.find_elements(self.CATEGORY_LINKS)
        return [link.text.strip() for link in links if link.text.strip()]

    def click_category(self, category_name: str):
        links = self.find_elements(self.CATEGORY_LINKS)
        for link in links:
            if link.text.strip().lower() == category_name.lower():
                link.click()
                self.log.info(f"Clicked category: {category_name}")
                return
        raise ValueError(f"Category '{category_name}' not found in navigation.")
