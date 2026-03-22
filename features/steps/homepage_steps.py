# features/steps/homepage_steps.py
# ─────────────────────────────────────────────────────────────
# STEP DEFINITIONS
# Each @given/@when/@then decorator maps a plain-English line from
# the .feature file to actual Selenium/Python code.
#
# HOW IT WORKS:
# Behave reads "When I click on the 'Mystery' category"
# → finds @when('I click on the "{category}" category')
# → runs the decorated function with category="Mystery"
#
# The `context` object is shared across all steps in a scenario —
# it holds the driver, page objects, and any test-wide state.
# ─────────────────────────────────────────────────────────────

from behave import given, when, then
from selenium.webdriver.common.by import By
from utils.driver_factory import DriverFactory
from pages.home_page import HomePage


def before_scenario(context, scenario):
    """Called automatically before each scenario — sets up the browser."""
    context.driver = DriverFactory.get_driver()
    context.page = HomePage(context.driver)


def after_scenario(context, scenario):
    """Called automatically after each scenario — quits browser."""
    if hasattr(context, "driver"):
        context.driver.quit()


@given('I am on the Books to Scrape homepage')
def step_open_homepage(context):
    context.page.open_homepage()


@then('the page title should contain "{expected_title}"')
def step_check_title(context, expected_title):
    actual = context.page.get_title()
    assert expected_title in actual, f"Expected '{expected_title}' in title, got '{actual}'"


@then('I should see at least 1 book on the page')
def step_books_present(context):
    books = context.page.get_books_on_page()
    assert len(books) >= 1, f"Expected at least 1 book, found {len(books)}"


@then('exactly 20 books should be displayed')
def step_twenty_books(context):
    books = context.page.get_books_on_page()
    assert len(books) == 20, f"Expected 20 books, got {len(books)}"


@when('I click on the "{category}" category')
def step_click_category(context, category):
    context.page.click_category(category)


@then('the page URL should contain "{fragment}"')
def step_url_contains(context, fragment):
    context.page.wait.wait_for_url_contains(fragment)
    current_url = context.driver.current_url
    assert fragment in current_url.lower(), f"Expected '{fragment}' in URL, got '{current_url}'"


@when('I click the next page button')
def step_click_next(context):
    context.page.go_to_next_page()
