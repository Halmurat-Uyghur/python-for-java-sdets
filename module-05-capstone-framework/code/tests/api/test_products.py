import pytest

from store.models import Product


@pytest.mark.api
def test_products_list_validates(api_client):
    res = api_client.get("/api/products")
    assert res.status_code == 200
    products = [Product.model_validate(p) for p in res.json()]  # pydantic validates the contract
    skus = {p.sku for p in products}
    assert {"BOOK", "PEN", "MUG"} <= skus
