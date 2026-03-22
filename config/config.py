# config/config.py
# ─────────────────────────────────────────────────────────────
# WHY A CONFIG FILE?
# All URLs, timeouts, and browser settings live in ONE place.
# If the URL changes, you edit here — not in 20 different tests.
# This is a standard practice in every production QA framework.
# ─────────────────────────────────────────────────────────────

BASE_URL = "http://books.toscrape.com"

# WHY books.toscrape.com?
# It is a purpose-built public sandbox for practising web scraping
# and automation. It has: dropdowns, pagination, navigation menus,
# product pages — everything needed to demonstrate real WebDriver skills.
# No login required. No ToS violations. Stable and always available.

BROWSER = "chrome"          # options: chrome | firefox | edge
HEADLESS = True             # True = runs without opening a browser window (needed for CI)
IMPLICIT_WAIT = 10          # seconds — global fallback wait
EXPLICIT_WAIT = 15          # seconds — used in wait_helper.py
PAGE_LOAD_TIMEOUT = 30      # seconds

# Test data
EXPECTED_TITLE = "Books to Scrape"
CATALOGUE_URL = f"{BASE_URL}/catalogue/"
