"""The three documented shapes of a barter row's end, shared by the barter tables.

A `barter_special.bss` row and the entries of `bartersubgroup.bss` and
`barter_normal.bss` end in `barter_category`, and only that field changed
between the layouts:

    Layout 3  u32 bit mask, bit N set for category N
    Layout 2  u8 holding the category number itself
    Layout 1  no barter_category

`bartersubgroup.bss` and `barter_normal.bss` hold Layout 3 from client 2863,
Layout 2 on clients 1690 to 2855 and Layout 1 on 1351 to 1685
(`GROUP_LIST_LAYOUTS`). `barter_special.bss` lists its own ranges.

Nothing in a file names its layout, so each parser reads it with the first
layout, in client order, that fills the space before the string table.
Layouts in docs/file-formats/bss/bartersubgroup_bss.md, barter_normal_bss.md
and barter_special_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import TypeVar

from _common.client_versions import ClientRange, client_order
from .category import category_numbers

_MASK = struct.Struct("<I")
_NUMBER = struct.Struct("<B")

Parsed = TypeVar("Parsed")


@dataclass(frozen=True)
class BarterLayout:
    """One documented row shape. `number` is its Layout N in the docs."""

    number: int
    # How barter_category is stored: a u32 mask, a u8 number, or None (no field).
    category: struct.Struct | None
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    @property
    def category_size(self) -> int:
        return self.category.size if self.category else 0

    def read_category(self, data: bytes, pos: int) -> dict:
        """`barter_category` as stored (None on Layout 1) and `barter_categories`, its category numbers."""
        if self.category is None:
            return {"barter_category": None, "barter_categories": []}
        (value,) = self.category.unpack_from(data, pos)
        numbers = category_numbers(value) if self.category is _MASK else [value] if value else []
        return {"barter_category": value, "barter_categories": numbers}


def barter_layouts(
    layout_3: tuple[ClientRange, ...],
    layout_2: tuple[ClientRange, ...],
    layout_1: tuple[ClientRange, ...],
) -> tuple[BarterLayout, ...]:
    """The three layouts, newest first, with one table's client ranges."""
    return (
        BarterLayout(3, _MASK, layout_3),
        BarterLayout(2, _NUMBER, layout_2),
        BarterLayout(1, None, layout_1),
    )


# bartersubgroup.bss and barter_normal.bss changed on the same clients.
GROUP_LIST_LAYOUTS = barter_layouts(
    (ClientRange(2863),),
    (ClientRange(1690, 2855),),
    (ClientRange(1351, 1685),),
)


def parse_with_layouts(
    layouts: Sequence[BarterLayout],
    file_name: str,
    parse: Callable[[BarterLayout], Parsed],
) -> Parsed:
    """`parse` under the first layout, in client order, that reads the file without a ValueError.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    breaks: list[str] = []
    for layout in client_order(layouts, lambda layout: layout.clients):
        try:
            return parse(layout)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{file_name} fits no known layout ({'; '.join(breaks)})")
