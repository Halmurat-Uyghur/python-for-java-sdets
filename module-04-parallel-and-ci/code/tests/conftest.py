"""Shared fixtures. `worker_id` (used in the demos) is provided by pytest-xdist itself."""

import pytest


@pytest.fixture
def sample_items() -> list[tuple[int, int]]:
    # price_cents, qty
    return [(1999, 2), (250, 3)]
