"""Pydantic contracts — request validation, response serialization, and the OpenAPI schema."""

from __future__ import annotations

from pydantic import BaseModel, Field


class Product(BaseModel):
    sku: str
    name: str
    price_cents: int
    stock: int
    tags: list[str] = []


class Item(BaseModel):
    sku: str
    qty: int = Field(gt=0)  # qty <= 0 is a 422 before your handler ever runs


class CheckoutRequest(BaseModel):
    items: list[Item]


class Line(BaseModel):
    sku: str
    qty: int
    subtotal_cents: int


class CheckoutResponse(BaseModel):
    lines: list[Line]
    total_cents: int
