"""Money — integer cents. The dataclass/dunder showcase (lessons 05 & 07)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Money:
    cents: int

    def __post_init__(self) -> None:
        if self.cents < 0:
            raise ValueError(f"Money cannot be negative: {self.cents} cents")

    @classmethod
    def of(cls, dollars: float) -> Money:
        """Money.of(39.99) -> Money(cents=3999) — no float cents ever stored."""
        return cls(round(dollars * 100))

    def __add__(self, other: Money) -> Money:
        return Money(self.cents + other.cents)

    def __str__(self) -> str:
        return f"${self.cents / 100:.2f}"
