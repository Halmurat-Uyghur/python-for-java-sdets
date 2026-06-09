"""pydantic validates at the boundary — run: uv run python examples/pydantic_boundary.py"""

from pydantic import ValidationError

from store.models import Order

good = Order.model_validate_json('{"sku": "BOOK", "qty": 2}')
print("parsed:", good)

try:
    Order.model_validate_json('{"sku": "BOOK", "qty": "two"}')
except ValidationError as exc:
    print("rejected:", exc.errors()[0]["msg"])
