# utils/driver_factory.py
# ─────────────────────────────────────────────────────────────
# WHY A DRIVER FACTORY?
# Instead of creating the browser driver inside every test file,
# we centralise it here. Tests just call DriverFactory.get_driver()
# and get a ready-to-use browser — no duplication, easy to swap
# Chrome for Firefox or Edge by changing one line in config.py.
#
# WHY webdriver-manager?
# It auto-downloads the correct ChromeDriver/GeckoDriver version
# that matches your installed browser. Without it, you'd manually
# download drivers and update them every time Chrome updates.
# ─────────────────────────────────────────────────────────────

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from config.config import BROWSER, HEADLESS, IMPLICIT_WAIT, PAGE_LOAD_TIMEOUT


class DriverFactory:
    """
    Creates and returns a configured WebDriver instance.
    Supports Chrome, Firefox, and Edge.
    Headless mode is automatically enabled for CI pipelines.
    """

    @staticmethod
    def get_driver():
        browser = BROWSER.lower()

        if browser == "chrome":
            options = webdriver.ChromeOptions()
            if HEADLESS:
                options.add_argument("--headless")          # No UI — required for Jenkins/GitHub Actions
            options.add_argument("--no-sandbox")            # Required in Docker/CI environments
            options.add_argument("--disable-dev-shm-usage") # Prevents crashes in low-memory CI
            options.add_argument("--window-size=1920,1080") # Fixed viewport for consistent screenshots
            options.add_argument("--disable-extensions")
            driver = webdriver.Chrome(
                service=ChromeService(ChromeDriverManager().install()),
                options=options
            )

        elif browser == "firefox":
            options = webdriver.FirefoxOptions()
            if HEADLESS:
                options.add_argument("--headless")
            driver = webdriver.Firefox(
                service=FirefoxService(GeckoDriverManager().install()),
                options=options
            )

        elif browser == "edge":
            options = webdriver.EdgeOptions()
            if HEADLESS:
                options.add_argument("--headless")
            driver = webdriver.Edge(
                service=EdgeService(EdgeChromiumDriverManager().install()),
                options=options
            )

        else:
            raise ValueError(f"Unsupported browser: '{browser}'. Choose chrome, firefox, or edge.")

        # Global implicit wait — driver waits up to N seconds before throwing NoSuchElementException
        driver.implicitly_wait(IMPLICIT_WAIT)
        driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
        driver.maximize_window()

        return driver
