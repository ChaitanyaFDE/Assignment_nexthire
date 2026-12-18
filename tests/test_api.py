"""Contract, status, and response-time checks for JSONPlaceholder."""

import pytest
import requests
from jsonschema import validate

BASE_URL = "https://jsonplaceholder.typicode.com"
ENDPOINT_SCHEMAS = [
    (
        "/posts",
        {
            "type": "object",
            "required": ["userId", "id", "title", "body"],
            "properties": {
                "userId": {"type": "integer"},
                "id": {"type": "integer"},
                "title": {"type": "string"},
                "body": {"type": "string"},
            },
        },
    ),
    (
        "/comments",
        {
            "type": "object",
            "required": ["postId", "id", "name", "email", "body"],
            "properties": {
                "postId": {"type": "integer"},
                "id": {"type": "integer"},
                "name": {"type": "string"},
                "email": {"type": "string"},
                "body": {"type": "string"},
            },
        },
    ),
    (
        "/users",
        {
            "type": "object",
            "required": ["id", "name", "username", "email"],
            "properties": {
                "id": {"type": "integer"},
                "name": {"type": "string"},
                "username": {"type": "string"},
                "email": {"type": "string"},
            },
        },
    ),
]


@pytest.mark.parametrize(("endpoint", "item_schema"), ENDPOINT_SCHEMAS)
def test_endpoint_status_response_time_and_schema(
    endpoint: str, item_schema: dict
) -> None:
    response = requests.get(f"{BASE_URL}{endpoint}", timeout=10)

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 2, (
        f"{endpoint} took {response.elapsed.total_seconds():.3f}s"
    )

    payload = response.json()
    assert isinstance(payload, list)
    assert payload, f"{endpoint} returned no records"
    for item in payload:
        validate(instance=item, schema=item_schema)


def test_all_posts_include_required_keys() -> None:
    response = requests.get(f"{BASE_URL}/posts", timeout=10)

    assert response.status_code == 200
    posts = response.json()
    required_keys = {"userId", "id", "title", "body"}
    assert isinstance(posts, list)
    assert all(required_keys.issubset(post) for post in posts)
