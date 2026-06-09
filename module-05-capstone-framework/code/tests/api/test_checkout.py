import pytest

from store.models import CheckoutResponse


@pytest.mark.api
def test_checkout_total(api_client):
    res = api_client.post("/api/checkout", json={"items": [{"sku": "BOOK", "qty": 2}]})
    assert res.status_code == 200
    body = CheckoutResponse.model_validate(res.json())
    assert body.total_cents == 7998
    assert body.lines[0].subtotal_cents == 7998


@pytest.mark.api
@pytest.mark.parametrize(
    "payload, status",
    [
        ({"items": [{"sku": "NOPE", "qty": 1}]}, 404),   # unknown sku
        ({"items": [{"sku": "MUG", "qty": 1}]}, 409),    # out of stock
        ({"items": [{"sku": "BOOK", "qty": 0}]}, 422),   # pydantic rejects qty <= 0
    ],
)
def test_checkout_error_paths(api_client, payload, status):
    assert api_client.post("/api/checkout", json=payload).status_code == status
