"""
conftest.py — Global pytest fixtures for the Automation Testing Framework.
Provides reusable setup/teardown for WebDriver, API client, and logging.
"""

import pytest
import logging
from utils.driver_factory import DriverFactory
from utils.api_client import APIClient
from utils.logger import get_logger

logger = get_logger(__name__)


@pytest.fixture(scope="session")
def base_url():
    """Returns the base URL for the application under test."""
    import yaml
    with open("config/config.yaml", "r") as f:
        config = yaml.safe_load(f)
    return config.get("base_url", "https://example.com")


@pytest.fixture(scope="session")
def api_base_url():
    """Returns the base URL for the API under test."""
    import yaml
    with open("config/config.yaml", "r") as f:
        config = yaml.safe_load(f)
    return config.get("api_base_url", "https://api.example.com")


@pytest.fixture(scope="function")
def driver(request):
    """
    Initializes and yields a Selenium WebDriver instance.
    Automatically quits the driver after each test.
    """
    browser = request.config.getoption("--browser", default="chrome")
    headless = request.config.getoption("--headless", default="false").lower() == "true"

    logger.info(f"Launching browser: {browser} | Headless: {headless}")
    web_driver = DriverFactory.get_driver(browser=browser, headless=headless)
    web_driver.maximize_window()

    yield web_driver

    logger.info("Quitting WebDriver")
    web_driver.quit()


@pytest.fixture(scope="session")
def api_client(api_base_url):
    """
    Returns a reusable API client instance.
    """
    return APIClient(base_url=api_base_url)


@pytest.fixture(autouse=True)
def log_test_name(request):
    """Logs the name of each test before and after execution."""
    logger.info(f"▶ Starting test: {request.node.name}")
    yield
    logger.info(f"✔ Finished test: {request.node.name}")


def pytest_addoption(parser):
    """Add custom CLI options for pytest."""
    parser.addoption("--browser", action="store", default="chrome",
                     help="Browser to use: chrome | firefox | edge")
    parser.addoption("--headless", action="store", default="false",
                     help="Run in headless mode: true | false")


def pytest_html_report_title(report):
    """Custom title for the HTML report."""
    report.title = "Automation Test Execution Report"
