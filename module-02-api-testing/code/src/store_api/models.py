"""Pydantic models — the API's request/response contracts.

FastAPI uses these to validate input and serialize output AND to auto-generate the
OpenAPI schema (which schemathesis reads later). This is the same POJO + Jackson +
Bean Validation role you know, collapsed into one class.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class Product(BaseModel):
    sku: str
    name: str
    price_cents: int


class CartItem(BaseModel):
    sku: str
    qty: int = Field(gt=0)  # qty <= 0 is a 422 before your code ever runs


class CheckoutRequest(BaseModel):
    items: list[CartItem]
    promo: str | None = None


class CheckoutResponse(BaseModel):
    subtotal_cents: int
    discount_cents: int
    tax_cents: int
    total_cents: int
