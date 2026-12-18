"""Fetch JSONPlaceholder posts, validate their shape, and save a sample."""

import json
from pathlib import Path
from typing import Any

import requests

API_URL = "https://jsonplaceholder.typicode.com/posts"
REQUIRED_POST_KEYS = {"userId", "id", "title", "body"}
OUTPUT_FILE = Path(__file__).parent / "data" / "first_5_posts.json"


def fetch_posts() -> list[dict[str, Any]]:
    """Fetch all posts and reject unsuccessful or malformed responses."""
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
    except requests.RequestException as exc:
        raise RuntimeError(f"Unable to fetch posts from {API_URL}: {exc}") from exc

    if response.status_code != 200:
        raise RuntimeError(f"Expected HTTP 200, received {response.status_code}")

    try:
        posts = response.json()
    except requests.exceptions.JSONDecodeError as exc:
        raise RuntimeError("The posts endpoint returned invalid JSON") from exc

    if not isinstance(posts, list):
        raise RuntimeError("Expected the posts response to be a JSON array")

    for index, post in enumerate(posts):
        if not isinstance(post, dict):
            raise RuntimeError(f"Post at index {index} is not a JSON object")
        missing_keys = REQUIRED_POST_KEYS.difference(post)
        if missing_keys:
            missing = ", ".join(sorted(missing_keys))
            raise RuntimeError(f"Post at index {index} is missing keys: {missing}")

    return posts


def save_first_five_posts(posts: list[dict[str, Any]]) -> Path:
    """Write up to five posts as formatted JSON and return the output path."""
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(
        json.dumps(posts[:5], indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return OUTPUT_FILE


def main() -> None:
    posts = fetch_posts()
    output_path = save_first_five_posts(posts)
    print(f"Validated {len(posts)} posts; saved the first 5 to {output_path}")


if __name__ == "__main__":
    main()
