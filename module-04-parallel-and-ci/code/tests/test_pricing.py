import time

import pytest

from store.pricing import cart_total, line_total


@pytest.mark.parametrize(
    "price,qty,expected",
    [(1999, 2, 3998), (250, 3, 750), (0, 9, 0), (100, 1, 100)],
)
def test_line_total(price, qty, expected):
    assert line_total(price, qty) == expected


@pytest.mark.slow
@pytest.mark.parametrize("n", range(8))
def test_slow_independent(n):
    time.sleep(0.25)  # stand in for an I/O-bound test (DB, HTTP, browser)
    assert cart_total([(100, n)]) == 100 * n
