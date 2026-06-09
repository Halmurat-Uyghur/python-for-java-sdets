"""Shared fixtures — a hermetic local server, and the page object, injected.

`page` comes from pytest-playwright (a fresh, isolated BrowserContext per test — the
@BeforeMethod browser setup you used to hand-write, gone). `store_url` serves the
static site/ folder on an ephemeral port so the suite never touches the network.
`store` navigates there and hands the test a ready page object.
"""

import functools
import http.server
import threading
from collections.abc import Iterator
from pathlib import Path

import pytest
from playwright.sync_api import Page

from pages.store_page import StorePage


@pytest.fixture(scope="session")
def store_url() -> Iterator[str]:
    site_dir = Path(__file__).parent.parent / "site"
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(site_dir))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{port}"
    server.shutdown()


@pytest.fixture
def store(page: Page, store_url: str) -> StorePage:
    page.goto(store_url)
    return StorePage(page)
