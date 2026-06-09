"""Deliberate type bugs mypy catches at edit time — run: uv run mypy examples/mypy_catches_this.py"""

from store.orders import find_price, line_total

# Bug 1: a str where an int is expected. javac rejects this at compile time; so does mypy.
total = line_total("3999", 2)

# Bug 2: find_price returns int | None. Dereference without a None check and mypy flags it —
# exactly where you'd otherwise hit a runtime NoneType error.
price = find_price("BOOK")
doubled = price * 2
