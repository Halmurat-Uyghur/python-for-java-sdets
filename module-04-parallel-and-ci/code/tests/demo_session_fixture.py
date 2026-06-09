"""DEMO: a session fixture runs once PER WORKER under -n (not once, like @BeforeSuite).

The fixture appends a line every time it runs. Inspect the log to see the count
(xdist captures worker stdout, so a print won't show — a file is the honest probe):

    uv run pytest -m demo tests/demo_session_fixture.py          # serial  -> log has 1 line
    uv run pytest -m demo tests/demo_session_fixture.py -n 2     # parallel -> log has 2 lines
"""

import tempfile
from pathlib import Path

import pytest

SETUP_LOG = Path(tempfile.gettempdir()) / "m4_setup_log.txt"


@pytest.fixture(scope="session")
def expensive_setup(worker_id):
    # A real @BeforeSuite-style setup (seed a DB, create a user). You expect ONE run.
    with SETUP_LOG.open("a") as log:
        log.write(f"setup ran in {worker_id}\n")
    return worker_id


@pytest.mark.demo
@pytest.mark.parametrize("i", range(4))
def test_uses_setup(expensive_setup, i):
    assert expensive_setup is not None
