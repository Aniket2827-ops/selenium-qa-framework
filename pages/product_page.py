# pages/product_page.py

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductPage(BasePage):
    """Page Object for an individual book detail page."""

    PRODUCT_TITLE       = (By.CSS_SELECTOR, "div.product_main h1")
    PRODUCT_PRICE       = (By.CSS_SELECTOR, "p.price_color")
    AVAILABILITY        = (By.CSS_SELECTOR, "p.availability")
    ADD_TO_BASKET_BTN   = (By.CSS_SELECTOR, "button.btn-add-to-basket")
    BREADCRUMB          = (By.CSS_SELECTOR, "ul.breadcrumb li")
    RATING              = (By.CSS_SELECTOR, "p.star-rating")

    def get_product_title(self) -> str:
        return self.get_text(self.PRODUCT_TITLE)

    def get_price(self) -> str:
        return self.get_text(self.PRODUCT_PRICE)

    def get_availability(self) -> str:
        return self.get_text(self.AVAILABILITY)

    def get_rating_class(self) -> str:
        """Returns star rating as text (One, Two, Three, Four, Five)."""
        element = self.find_element(self.RATING)
        classes = element.get_attribute("class").split()
        rating_words = ["One", "Two", "Three", "Four", "Five"]
        for word in rating_words:
            if word in classes:
                return word
        return "Unknown"

    def is_add_to_basket_visible(self) -> bool:
        return self.is_element_visible(self.ADD_TO_BASKET_BTN)
