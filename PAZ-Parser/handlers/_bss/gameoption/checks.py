"""Checks that tell a `gameoption.bss` read with the right layout from a shifted one.

Nothing in the file names its layout, and a wrong one can walk to its end: the
live runs up to `ItemMarket` read every client from 805 to 2970 without an error. A shifted
read shows in the values instead: a needed field is 0, a flag is neither 0 nor
1, or a float has a size no option value has. The layouts that cover the whole
record also have to end at the string table (`parser.py`). Each test client
from 1474 to 3561 passes under one full layout at most.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol


# The first block of the newer heads is zero bytes. An older, shorter block read
# with it would swallow the field after it.
_ZERO_BLOCK = "unknown_04"
# Fields that hold a value on every client the layouts cover.
_NEVER_ZERO = frozenset({
    "inn_rental_time",
    "password_length_max",
    "reset_awakening_need_exp",
    "attack_to_servant_rate",
    "re_awakening_item_key",
    "mating_time",
    "item_market_register_count_per_user",
})
# Integers read as f32 come out near 1e-40, shifted floats as huge values.
_SMALLEST_FLOAT = 1e-6
_LARGEST_FLOAT = 1e9


class ReadField(Protocol):
    @property
    def name(self) -> str: ...


class ReadValue(Protocol):
    @property
    def offset(self) -> int: ...

    @property
    def field(self) -> ReadField: ...

    @property
    def value(self) -> int | float | bytes | tuple: ...


def check_values(values: Sequence[ReadValue]) -> None:
    """Raise ValueError at the first value that shows a shifted read."""
    for item in values:
        problem = _problem(item)
        if problem:
            raise ValueError(f"`{item.field.name}` at 0x{item.offset:X} {problem}")


def _problem(item: ReadValue) -> str:
    """What is wrong with the value, or ''."""
    name, value = item.field.name, item.value
    if name == _ZERO_BLOCK and isinstance(value, bytes) and any(value):
        return "is not all 0"
    if name in _NEVER_ZERO and not value:
        return "is 0"
    if getattr(item.field, "kind", "") == "flag" and value not in (0, 1):
        return f"is {value}, not a flag"
    if isinstance(value, float) and value and not _SMALLEST_FLOAT < abs(value) < _LARGEST_FLOAT:
        return f"is {value:g}, not an option value"
    return ""
