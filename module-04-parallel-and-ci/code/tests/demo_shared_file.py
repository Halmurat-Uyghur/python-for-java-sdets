"""DEMO: shared external state is the real parallel hazard — not in-memory objects.

`test_shared_file_BAD` has every test hammer the SAME file path; under -n, workers in
separate processes clobber each other -> flaky failures. `test_shared_file_FIXED` uses
pytest's per-test `tmp_path`, so it's green serial OR parallel.

    uv run pytest -m demo -k BAD   -n auto     # failures (the collision)
    uv run pytest -m demo -k FIXED -n auto     # green
"""

import tempfile
from pathlib import Path

import pytest

SHARED = Path(tempfile.gettempdir()) / "m4_orders_demo.txt"


@pytest.mark.demo
@pytest.mark.parametrize("worker", range(12))
def test_shared_file_BAD(worker):
    SHARED.write_text(f"order-{worker}")          # the SAME path for every test
    assert SHARED.read_text() == f"order-{worker}"  # another worker may have clobbered it


@pytest.mark.demo
@pytest.mark.parametrize("worker", range(12))
def test_shared_file_FIXED(worker, tmp_path):
    mine = tmp_path / "orders.txt"                # tmp_path is unique per test
    mine.write_text(f"order-{worker}")
    assert mine.read_text() == f"order-{worker}"  # always green
