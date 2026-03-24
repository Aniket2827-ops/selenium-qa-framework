 # tests/test_github.py
 
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
 
 
GITHUB_URL      = "https://github.com"
GITHUB_REPO     = "https://github.com/Aniket2827-ops/selenium-qa-framework"
GITHUB_USERNAME = "Aniket2827-ops"
REPO_NAME       = "selenium-qa-framework"
 
 
class TestGitHub:
 
    def test_github_homepage_loads(self, driver):
        """Verify GitHub homepage loads with correct title."""
        driver.get(GITHUB_URL)
        assert "GitHub" in driver.title
 
    def test_own_repo_page_loads(self, driver):
        """Open our own repo and verify it loads."""
        driver.get(GITHUB_REPO)
        wait = WebDriverWait(driver, 15)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        assert REPO_NAME in driver.title.lower() or "selenium" in driver.title.lower()
 
    def test_repo_has_readme(self, driver):
        """Verify README section is visible on repo page."""
        driver.get(GITHUB_REPO)
        wait = WebDriverWait(driver, 15)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        page_source = driver.page_source.lower()
        assert "readme" in page_source
 
    def test_repo_contains_key_files(self, driver):
        """Verify our repo contains expected folders."""
        driver.get(GITHUB_REPO)
        wait = WebDriverWait(driver, 15)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        page_source = driver.page_source.lower()
        for item in ["tests", "pages", "utils", "jenkinsfile"]:
            assert item in page_source, f"Missing: {item}"
 
    def test_github_profile_loads(self, driver):
        """Verify our GitHub profile page is publicly accessible."""
        driver.get(f"{GITHUB_URL}/{GITHUB_USERNAME}")
        wait = WebDriverWait(driver, 15)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        assert "github" in driver.title.lower()
 
    def test_search_own_repo(self, driver):
        """Search GitHub for our repo name and verify results load."""
        driver.get(f"{GITHUB_URL}/search?q={REPO_NAME}&type=repositories")
        wait = WebDriverWait(driver, 15)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        assert "search" in driver.current_url.lower()