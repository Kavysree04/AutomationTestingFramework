"""
api_client.py — Reusable REST API client for automation testing.
Supports GET, POST, PUT, PATCH, DELETE with logging and response validation.
"""

import requests
from typing import Optional, Dict, Any
from utils.logger import get_logger

logger = get_logger(__name__)


class APIClient:
    """
    A reusable HTTP API client wrapping the `requests` library.
    Provides centralized logging, error handling, and response utilities.
    """

    def __init__(self, base_url: str, default_headers: Optional[Dict] = None):
        """
        Initialize the API client.

        Args:
            base_url (str): Base URL for all API requests.
            default_headers (dict): Default headers applied to every request.
        """
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update(default_headers or {"Content-Type": "application/json"})
        logger.info(f"APIClient initialized with base URL: {self.base_url}")

    def set_auth_token(self, token: str):
        """Set Bearer token for authenticated requests."""
        self.session.headers.update({"Authorization": f"Bearer {token}"})
        logger.info("Auth token set in session headers.")

    def get(self, endpoint: str, params: Optional[Dict] = None, **kwargs) -> requests.Response:
        """Send a GET request."""
        url = self._build_url(endpoint)
        logger.info(f"GET {url} | params={params}")
        response = self.session.get(url, params=params, **kwargs)
        self._log_response(response)
        return response

    def post(self, endpoint: str, payload: Optional[Dict] = None, **kwargs) -> requests.Response:
        """Send a POST request."""
        url = self._build_url(endpoint)
        logger.info(f"POST {url} | body={payload}")
        response = self.session.post(url, json=payload, **kwargs)
        self._log_response(response)
        return response

    def put(self, endpoint: str, payload: Optional[Dict] = None, **kwargs) -> requests.Response:
        """Send a PUT request."""
        url = self._build_url(endpoint)
        logger.info(f"PUT {url} | body={payload}")
        response = self.session.put(url, json=payload, **kwargs)
        self._log_response(response)
        return response

    def patch(self, endpoint: str, payload: Optional[Dict] = None, **kwargs) -> requests.Response:
        """Send a PATCH request."""
        url = self._build_url(endpoint)
        logger.info(f"PATCH {url} | body={payload}")
        response = self.session.patch(url, json=payload, **kwargs)
        self._log_response(response)
        return response

    def delete(self, endpoint: str, **kwargs) -> requests.Response:
        """Send a DELETE request."""
        url = self._build_url(endpoint)
        logger.info(f"DELETE {url}")
        response = self.session.delete(url, **kwargs)
        self._log_response(response)
        return response

    def assert_status(self, response: requests.Response, expected_status: int):
        """Assert that the response has the expected HTTP status code."""
        actual = response.status_code
        assert actual == expected_status, (
            f"Expected status {expected_status}, got {actual}. "
            f"Response body: {response.text}"
        )

    def _build_url(self, endpoint: str) -> str:
        return f"{self.base_url}/{endpoint.lstrip('/')}"

    def _log_response(self, response: requests.Response):
        logger.info(f"Response: {response.status_code} | URL: {response.url}")
        if not response.ok:
            logger.warning(f"Non-2xx response: {response.status_code} — {response.text[:300]}")
