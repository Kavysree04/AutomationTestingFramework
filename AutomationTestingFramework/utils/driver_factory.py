"""
driver_factory.py — Reusable WebDriver factory.
Supports Chrome, Firefox, and Edge with optional headless mode.
"""

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from utils.logger import get_logger

logger = get_logger(__name__)


class DriverFactory:
    """Factory class to create and configure WebDriver instances."""

    @staticmethod
    def get_driver(browser: str = "chrome", headless: bool = False) -> webdriver.Remote:
        """
        Returns a configured WebDriver instance.

        Args:
            browser (str): Browser name — 'chrome', 'firefox', or 'edge'.
            headless (bool): Whether to run browser in headless mode.

        Returns:
            WebDriver instance.
        """
        browser = browser.lower().strip()

        if browser == "chrome":
            return DriverFactory._get_chrome_driver(headless)
        elif browser == "firefox":
            return DriverFactory._get_firefox_driver(headless)
        elif browser == "edge":
            return DriverFactory._get_edge_driver(headless)
        else:
            raise ValueError(f"Unsupported browser: '{browser}'. Choose from: chrome, firefox, edge.")

    @staticmethod
    def _get_chrome_driver(headless: bool) -> webdriver.Chrome:
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        options.add_experimental_option("excludeSwitches", ["enable-logging"])

        logger.info("Initializing Chrome WebDriver")
        return webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options
        )

    @staticmethod
    def _get_firefox_driver(headless: bool) -> webdriver.Firefox:
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("--headless")

        logger.info("Initializing Firefox WebDriver")
        return webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install()),
            options=options
        )

    @staticmethod
    def _get_edge_driver(headless: bool) -> webdriver.Edge:
        options = webdriver.EdgeOptions()
        if headless:
            options.add_argument("--headless=new")

        logger.info("Initializing Edge WebDriver")
        return webdriver.Edge(
            service=EdgeService(EdgeChromiumDriverManager().install()),
            options=options
        )
