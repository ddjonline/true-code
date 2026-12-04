"""Small statistics helpers that fail loudly instead of guessing."""

from __future__ import annotations


def mean(values: list[float]) -> float:
    """Return the arithmetic mean of *values*.

    Raises:
        ValueError: If *values* is empty, because there is no meaningful
            "average of nothing" to return.
    """
    if not values:
        raise ValueError("mean of an empty sequence is undefined")
    return sum(values) / len(values)
