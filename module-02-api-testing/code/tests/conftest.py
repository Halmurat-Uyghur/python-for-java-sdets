"""Shared fixtures — the API client, injected.

TestClient is a subclass of httpx.Client, so `client.get(...)` IS httpx. It drives
the FastAPI app in-process (no running server, no network) — hermetic and fast.
Against a real deployed service you'd swap one line:
    httpx.Client(base_url="https://staging.example.com")
and every test below is unchanged. That's the point: the transport varies, the
httpx + pydantic assertions don't.
"""

from collections.abc import Iterator

import pytest
from fastapi.testclient import TestClient

from store_api.app import app


@pytest.fixture(scope="session")
def client() -> Iterator[TestClient]:
    with TestClient(app) as c:
        yield c  # your reusable REST Assured RequestSpecification, as a fixture
