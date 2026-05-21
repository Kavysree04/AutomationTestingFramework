"""
test_api_validation.py — REST API automation tests.
Tests CRUD operations, response validation, and schema checks using JSONPlaceholder.
"""

import pytest
import allure
import jsonschema
from utils.logger import get_logger

logger = get_logger(__name__)

# JSON Schema for user object
USER_SCHEMA = {
    "type": "object",
    "required": ["id", "name", "email"],
    "properties": {
        "id":    {"type": "integer"},
        "name":  {"type": "string"},
        "email": {"type": "string"}
    }
}

POST_SCHEMA = {
    "type": "object",
    "required": ["id", "title", "body", "userId"],
    "properties": {
        "id":     {"type": "integer"},
        "title":  {"type": "string"},
        "body":   {"type": "string"},
        "userId": {"type": "integer"}
    }
}


@allure.feature("API Testing")
@allure.story("Users Endpoint")
class TestUsersAPI:

    @allure.title("GET /users — Returns list of users with status 200")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_all_users(self, api_client):
        """Verify GET /users returns 200 and a non-empty list."""
        response = api_client.get("/users")
        api_client.assert_status(response, 200)

        data = response.json()
        assert isinstance(data, list), "Response should be a list"
        assert len(data) > 0, "Users list should not be empty"
        logger.info(f"Fetched {len(data)} users")

    @allure.title("GET /users/1 — Returns single user with correct schema")
    def test_get_single_user(self, api_client):
        """Verify GET /users/1 returns a valid user object."""
        response = api_client.get("/users/1")
        api_client.assert_status(response, 200)

        user = response.json()
        jsonschema.validate(instance=user, schema=USER_SCHEMA)
        assert user["id"] == 1
        logger.info(f"Fetched user: {user['name']}")

    @allure.title("GET /users/9999 — Non-existent user returns 404")
    def test_get_nonexistent_user(self, api_client):
        """Verify that requesting a non-existent user returns 404."""
        response = api_client.get("/users/9999")
        api_client.assert_status(response, 404)
        logger.info("404 confirmed for non-existent user")


@allure.feature("API Testing")
@allure.story("Posts Endpoint — CRUD Operations")
class TestPostsAPI:

    @allure.title("GET /posts — Returns list of posts")
    def test_get_all_posts(self, api_client):
        """Verify GET /posts returns 200 with a list of posts."""
        response = api_client.get("/posts")
        api_client.assert_status(response, 200)
        data = response.json()
        assert len(data) > 0
        logger.info(f"Fetched {len(data)} posts")

    @allure.title("POST /posts — Create new post returns 201")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_post(self, api_client):
        """Verify that POST /posts creates a new resource with status 201."""
        payload = {
            "title": "Automated Test Post",
            "body": "This post was created by an automated test script.",
            "userId": 1
        }
        response = api_client.post("/posts", payload=payload)
        api_client.assert_status(response, 201)

        created = response.json()
        assert created["title"] == payload["title"]
        assert "id" in created
        logger.info(f"Created post with ID: {created['id']}")

    @allure.title("PUT /posts/1 — Update post returns 200")
    def test_update_post(self, api_client):
        """Verify PUT /posts/1 updates the resource successfully."""
        payload = {
            "id": 1,
            "title": "Updated Title via Automation",
            "body": "Updated body content.",
            "userId": 1
        }
        response = api_client.put("/posts/1", payload=payload)
        api_client.assert_status(response, 200)

        updated = response.json()
        assert updated["title"] == payload["title"]
        logger.info(f"Post updated: {updated['title']}")

    @allure.title("DELETE /posts/1 — Delete post returns 200")
    def test_delete_post(self, api_client):
        """Verify DELETE /posts/1 deletes the resource successfully."""
        response = api_client.delete("/posts/1")
        api_client.assert_status(response, 200)
        logger.info("Post deleted successfully")

    @allure.title("GET /posts — Validate response schema")
    def test_post_schema_validation(self, api_client):
        """Validate that each post object conforms to expected schema."""
        response = api_client.get("/posts/1")
        api_client.assert_status(response, 200)
        post = response.json()
        jsonschema.validate(instance=post, schema=POST_SCHEMA)
        logger.info("Schema validation passed for /posts/1")


@allure.feature("API Testing")
@allure.story("Response Headers")
class TestAPIHeaders:

    @allure.title("Verify Content-Type header is application/json")
    def test_content_type_header(self, api_client):
        """Verify response Content-Type is JSON."""
        response = api_client.get("/posts/1")
        content_type = response.headers.get("Content-Type", "")
        assert "application/json" in content_type, f"Unexpected Content-Type: {content_type}"
        logger.info(f"Content-Type verified: {content_type}")
