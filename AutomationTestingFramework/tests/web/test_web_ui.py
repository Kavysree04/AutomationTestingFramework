"""
test_web_ui.py — Selenium-based UI automation tests for web applications.
Tests login, navigation, form submission, and page validation.
"""

import pytest
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger

logger = get_logger(__name__)


@allure.feature("Web UI Automation")
@allure.story("Homepage Validation")
class TestWebHomepage:

    @allure.title("Verify homepage loads and title is present")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_homepage_loads(self, driver, base_url):
        """Validate that the homepage loads successfully."""
        logger.info(f"Navigating to: {base_url}")
        driver.get(base_url)

        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )

        assert driver.title, "Page title should not be empty"
        logger.info(f"Page title: {driver.title}")

    @allure.title("Verify page URL matches expected base URL")
    @allure.severity(allure.severity_level.NORMAL)
    def test_page_url(self, driver, base_url):
        """Validate that the current URL matches base URL after load."""
        driver.get(base_url)
        current_url = driver.current_url
        assert base_url in current_url, f"Expected URL to contain {base_url}, got {current_url}"

    @allure.title("Verify page loads within acceptable time")
    def test_page_load_performance(self, driver, base_url):
        """Check navigation timing using JS Performance API."""
        driver.get(base_url)

        load_time = driver.execute_script(
            "return window.performance.timing.loadEventEnd - window.performance.timing.navigationStart"
        )
        logger.info(f"Page load time: {load_time}ms")
        assert load_time < 10000, f"Page load took too long: {load_time}ms (limit: 10000ms)"


@allure.feature("Web UI Automation")
@allure.story("Form Interaction")
class TestWebForms:

    @allure.title("Verify text input accepts and clears value")
    def test_text_input(self, driver, base_url):
        """Test that input fields accept and retain typed values."""
        driver.get(base_url)

        inputs = driver.find_elements(By.TAG_NAME, "input")
        text_inputs = [i for i in inputs if i.get_attribute("type") in ("text", "email", "search", "")]

        if text_inputs:
            test_input = text_inputs[0]
            test_input.clear()
            test_input.send_keys("AutomationTest@2024")
            value = test_input.get_attribute("value")
            assert "AutomationTest" in value, f"Input did not retain typed value. Got: {value}"
            logger.info(f"Text input test passed with value: {value}")
        else:
            pytest.skip("No text input fields found on page")

    @allure.title("Verify buttons are clickable and present")
    def test_buttons_clickable(self, driver, base_url):
        """Verify at least one button/CTA is present and enabled on the page."""
        driver.get(base_url)
        buttons = driver.find_elements(By.TAG_NAME, "button")
        if not buttons:
            buttons = driver.find_elements(By.XPATH, "//input[@type='submit']")

        assert len(buttons) > 0, "No buttons found on the page"
        enabled_buttons = [b for b in buttons if b.is_enabled()]
        assert len(enabled_buttons) > 0, "No enabled buttons found"
        logger.info(f"Found {len(enabled_buttons)} enabled button(s) on page")


@allure.feature("Web UI Automation")
@allure.story("Navigation")
class TestWebNavigation:

    @allure.title("Verify browser back/forward navigation")
    def test_browser_back_forward(self, driver, base_url):
        """Test browser back and forward navigation."""
        driver.get(base_url)
        initial_url = driver.current_url

        links = driver.find_elements(By.TAG_NAME, "a")
        valid_links = [l for l in links if l.get_attribute("href") and l.get_attribute("href").startswith("http")]

        if valid_links:
            valid_links[0].click()
            WebDriverWait(driver, 10).until(EC.url_changes(initial_url))

            driver.back()
            WebDriverWait(driver, 10).until(EC.url_to_be(initial_url))
            assert driver.current_url == initial_url
            logger.info("Browser back/forward navigation passed")
        else:
            pytest.skip("No navigable links found on page")
