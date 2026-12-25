"""Cell texts of the retired siege option tables (`siegeoption_tables.py`)."""

from __future__ import annotations

from collections.abc import Sequence


def number_text(value: float) -> str:
    """`-1130305.5` -> `-1,130,305.5`: at most two decimals, no trailing zeros."""
    return f"{value:,.2f}".rstrip("0").rstrip(".")


def vector_text(values: Sequence[float]) -> str:
    """`x, y, z` of a position or a box size."""
    return ", ".join(f"{value:.2f}".rstrip("0").rstrip(".") for value in values)


def cost_step_text(entry: Sequence[float]) -> str:
    """`240: 2`: the base value a cost starts at and the cost."""
    base_value, cost = entry
    return f"{number_text(base_value)}: {number_text(cost)}"
