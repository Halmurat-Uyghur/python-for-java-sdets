"""Shared fixtures — the integration seam. One live FastAPI server, two test lenses.

`live_server` runs the real app on an OS-assigned port (port 0 → a UNIQUE port per
xdist worker, so parallel runs don't collide — the Module 4 lesson, applied). `api_client`
points httpx at it; `store` points Playwright at it. Both layers hit one running app.
"""

import socket
import threading
import time
from collections.abc import Iterator

import httpx
import pytest
import uvicorn
from playwright.sync_api import Page

from pages.store_page import StorePage

from store.app import app


def _free_port() -> int:
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))  # 0 = OS picks a free port (unique per worker)
    port = sock.getsockname()[1]
    sock.close()
    return port


@pytest.fixture(scope="session")
def live_server() -> Iterator[str]:
    port = _free_port()
    server = uvicorn.Server(
        uvicorn.Config(app, host="127.0.0.1", port=port, log_level="warning")
    )
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    while not server.started:  # poll readiness — no fixed sleep
        time.sleep(0.05)
    yield f"http://127.0.0.1:{port}"
    server.should_exit = True
    thread.join(timeout=5)


@pytest.fixture
def api_client(live_server: str) -> Iterator[httpx.Client]:
    with httpx.Client(base_url=live_server) as client:
        yield client


@pytest.fixture
def store(page: Page, live_server: str) -> StorePage:
    page.goto(live_server)
    return StorePage(page)
