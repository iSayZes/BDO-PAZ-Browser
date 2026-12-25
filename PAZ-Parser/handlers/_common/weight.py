"""Weights, which the tables store in ten-thousandths of an LT."""

from __future__ import annotations

from .binary import whole_float


_WEIGHT_PER_LT = 10_000


def weight_lt(value: int) -> float | int:
    """The stored weight in LT: 1,000 is 0.1 LT, 1,000,000 is 100 LT."""
    return whole_float(value / _WEIGHT_PER_LT)
