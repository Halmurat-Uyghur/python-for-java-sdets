"""POST /checkout — parametrized happy paths + the two 422 validation paths.

The promo table is your @DataProvider; the 422 cases show how FastAPI/pydantic
reject bad input before your handler runs (pydantic) and how the handler rejects
bad domain values explicitly.
"""

import pytest

from contracts import CheckoutOut


@pytest.mark.parametrize(
    "promo, expected_total_cents",
    [
        (None, 7910),         # 2*3500 = 7000 subtotal, +13% tax
        ("WELCOME10", 7119),  # 10% off -> 6300, +13% tax
        ("VIP25", 5932),      # 25% off -> 5250, +13% tax
    ],
)
def test_checkout_applies_promo(client, promo, expected_total_cents):
    body = {"items": [{"sku": "BOOK", "qty": 2}], "promo": promo}
    resp = client.post("/checkout", json=body)
    assert resp.status_code == 200
    out = CheckoutOut.model_validate_json(resp.text)
    assert out.total_cents == expected_total_cents


def test_unknown_promo_is_422(client):
    resp = client.post("/checkout", json={"items": [{"sku": "PEN", "qty": 1}], "promo": "BOGUS"})
    assert resp.status_code == 422
    assert "BOGUS" in resp.text


def test_nonpositive_qty_rejected_by_pydantic(client):
    # qty=0 violates Field(gt=0) — FastAPI returns 422 before checkout() ever runs.
    resp = client.post("/checkout", json={"items": [{"sku": "PEN", "qty": 0}]})
    assert resp.status_code == 422
