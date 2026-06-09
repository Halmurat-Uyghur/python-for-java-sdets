"""Domain exceptions (lesson 06)."""


class OutOfStockError(Exception):
    """Raised when a cart asks for more units than are in stock."""
