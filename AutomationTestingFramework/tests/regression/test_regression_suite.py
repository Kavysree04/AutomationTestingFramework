"""
test_regression_suite.py — Full regression test suite.
Combines web, API, and integration checks into a single reusable suite.
"""

import pytest
import allure
from utils.logger import get_logger
from utils.report_generator import ReportGenerator

logger = get_logger(__name__)
report = ReportGenerator()


@allure.feature("Regression Suite")
@allure.story("API Health Checks")
class TestAPIRegression:

    @allure.title("[REG-API-001] Validate /users endpoint returns data")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_reg_api_users(self, api_client):
        import time
        start = time.time()
        response = api_client.get("/users")
        duration = time.time() - start

        api_client.assert_status(response, 200)
        data = response.json()
        assert len(data) >= 10, "Expected at least 10 users in regression dataset"
        report.add_result("REG-API-001: GET /users", "PASS", duration)
        logger.info(f"REG-API-001 passed | {len(data)} users | {duration:.2f}s")

    @allure.title("[REG-API-002] Validate /posts endpoint returns data")
    def test_reg_api_posts(self, api_client):
        import time
        start = time.time()
        response = api_client.get("/posts")
        duration = time.time() - start

        api_client.assert_status(response, 200)
        data = response.json()
        assert len(data) >= 50
        report.add_result("REG-API-002: GET /posts", "PASS", duration)

    @allure.title("[REG-API-003] Validate /todos endpoint returns data")
    def test_reg_api_todos(self, api_client):
        import time
        start = time.time()
        response = api_client.get("/todos")
        duration = time.time() - start

        api_client.assert_status(response, 200)
        data = response.json()
        assert len(data) >= 100
        completed = [t for t in data if t["completed"]]
        report.add_result("REG-API-003: GET /todos", "PASS", duration)
        logger.info(f"{len(completed)}/{len(data)} todos completed")

    @allure.title("[REG-API-004] Validate POST creates resource")
    def test_reg_api_create_resource(self, api_client):
        import time
        payload = {"title": "Regression Test Post", "body": "Regression body", "userId": 5}
        start = time.time()
        response = api_client.post("/posts", payload=payload)
        duration = time.time() - start

        api_client.assert_status(response, 201)
        report.add_result("REG-API-004: POST /posts", "PASS", duration)


@allure.feature("Regression Suite")
@allure.story("Data Integrity Checks")
class TestDataIntegrityRegression:

    @allure.title("[REG-DATA-001] Validate user IDs are unique")
    def test_unique_user_ids(self, api_client):
        response = api_client.get("/users")
        users = response.json()
        ids = [u["id"] for u in users]
        assert len(ids) == len(set(ids)), "Duplicate user IDs found!"
        logger.info(f"All {len(ids)} user IDs are unique")

    @allure.title("[REG-DATA-002] Validate all users have email addresses")
    def test_user_email_not_empty(self, api_client):
        response = api_client.get("/users")
        users = response.json()
        for user in users:
            assert user.get("email"), f"User {user['id']} has no email"
        logger.info("All users have valid email addresses")

    @allure.title("[REG-DATA-003] Validate post titles are non-empty")
    def test_post_titles_not_empty(self, api_client):
        response = api_client.get("/posts")
        posts = response.json()
        empty_titles = [p for p in posts if not p.get("title", "").strip()]
        assert len(empty_titles) == 0, f"{len(empty_titles)} posts have empty titles"
        logger.info(f"All {len(posts)} post titles are non-empty")


@allure.feature("Regression Suite")
@allure.story("Performance Baseline")
class TestPerformanceRegression:

    @allure.title("[REG-PERF-001] GET /users responds within 2 seconds")
    def test_api_response_time_users(self, api_client):
        import time
        start = time.time()
        response = api_client.get("/users")
        elapsed = time.time() - start

        assert elapsed < 2.0, f"Response too slow: {elapsed:.2f}s (limit: 2s)"
        logger.info(f"Response time: {elapsed:.2f}s ✔")

    @allure.title("[REG-PERF-002] GET /posts responds within 2 seconds")
    def test_api_response_time_posts(self, api_client):
        import time
        start = time.time()
        response = api_client.get("/posts")
        elapsed = time.time() - start

        assert elapsed < 2.0, f"Response too slow: {elapsed:.2f}s"
        logger.info(f"Response time: {elapsed:.2f}s ✔")
