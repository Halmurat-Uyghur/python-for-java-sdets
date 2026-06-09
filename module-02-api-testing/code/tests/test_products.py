"""GET endpoints — status, body schema, and the 404 path.

Compare with restassured-reference/StoreApiTest.java: the given/when/then chain
becomes request + plain asserts + one pydantic validate.
"""

import pytest

from contracts import ProductOut


@pytest.mark.smoke
def test_list_products(client):
    resp = client.get("/products")
    assert resp.status_code == 200
    products = [ProductOut.model_validate(p) for p in resp.json()]  # validate every row
    assert {p.sku for p in products} == {"BOOK", "PEN"}


@pytest.mark.parametrize(
    "sku, expected_name",
    [("BOOK", "The Pragmatic Programmer"), ("PEN", "Gel Pen")],
)
def test_get_product(client, sku, expected_name):
    resp = client.get(f"/products/{sku}")
    assert resp.status_code == 200
    product = ProductOut.model_validate_json(resp.text)  # parse + schema-assert in one line
    assert product.name == expected_name


def test_unknown_product_returns_404(client):
    resp = client.get("/products/NOPE")
    assert resp.status_code == 404
    assert "NOPE" in resp.json()["detail"]
