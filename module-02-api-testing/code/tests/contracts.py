"""The response schemas YOUR TESTS own.

Deliberately separate from the app's own models. In real black-box API testing you
do NOT import the service's classes — you declare the shape you expect and validate
the response against it. If the API drifts from this contract, the test fails loudly.
This is your Jackson POJO + assertThat, enforced in one `model_validate` call.
"""

from pydantic import BaseModel


class ProductOut(BaseModel):
    sku: str
    name: str
    price_cents: int


class CheckoutOut(BaseModel):
    subtotal_cents: int
    discount_cents: int
    tax_cents: int
    total_cents: int
