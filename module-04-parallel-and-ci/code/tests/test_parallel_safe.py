"""Independent tests with no shared state — they parallelize cleanly under -n auto."""

from store.pricing import cart_total


def test_total_from_fixture(sample_items):
    assert cart_total(sample_items) == 4748


def test_independent_a():
    assert cart_total([(100, 5)]) == 500


def test_independent_b():
    assert cart_total([]) == 0


def test_independent_c():
    assert cart_total([(999, 3), (1, 1)]) == 2998
