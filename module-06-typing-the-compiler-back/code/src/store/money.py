"""A fully typed value object — mypy --strict has nothing to complain about here."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Money:
    cents: int

    @classmethod
    def of(cls, dollars: float) -> Money:
        return cls(round(dollars * 100))

    def __str__(self) -> str:
        return f"${self.cents / 100:.2f}"
