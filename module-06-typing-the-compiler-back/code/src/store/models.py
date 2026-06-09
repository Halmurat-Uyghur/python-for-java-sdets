"""The boundary: pydantic validates external data at runtime — the check static types can't do."""

from __future__ import annotations

from pydantic import BaseModel, Field


class Order(BaseModel):
    sku: str
    qty: int = Field(gt=0)  # qty <= 0 is rejected at parse time, not by your handler
