"""`bartersubgroup.bss`: the barter sub groups, a trade item list and a material list.

    PABR | u32 group_count | group_count x group
    | u32 material_group_count | material_group_count x group
    | u32 0 (empty string table) | u32 string_table_start | u32 0
    group: u32 entry_count | entry_count x entry
    entry: u32 barter_sub_group | u32 select_rate | u32 barter_cost
           | 56-byte Exchange | barter_category

`barter_category` is a u32 bit mask on Layout 3 (72-byte entry), a u8
category number on Layout 2 (69 bytes) and missing on Layout 1 (68 bytes),
see `_bss/barter/layouts.py`. Full layout in
docs/file-formats/bss/bartersubgroup_bss.md. The Exchange is read by
`_bss/barter/exchange.py`, the two lists by `_bss/barter/group_lists.py`.
"""

from __future__ import annotations

import struct

from _bss.barter.exchange import read_exchange
from _bss.barter.group_lists import group_spans
from _bss.barter.layouts import GROUP_LIST_LAYOUTS, BarterLayout
from _common.client_versions import parse_with_layouts

FILE_NAME = "bartersubgroup.bss"
LAYOUTS = GROUP_LIST_LAYOUTS
# The entry before barter_category.
_ENTRY_BASE_SIZE = 0x44
# Layout 3, the live entry.
ENTRY_SIZE = _ENTRY_BASE_SIZE + LAYOUTS[0].category_size

# A group's head is its entry count alone.
_GROUP_HEAD = struct.Struct("<I")
_HEAD = struct.Struct("<III")
_EXCHANGE = 0x0C


def _read_entry(data: bytes, pos: int, is_material: bool, layout: BarterLayout) -> dict:
    barter_sub_group, select_rate, barter_cost = _HEAD.unpack_from(data, pos)
    return {
        "barter_sub_group": barter_sub_group,
        "is_material": is_material,
        "select_rate": select_rate,
        "barter_cost": barter_cost,
        **read_exchange(data, pos + _EXCHANGE),
        **layout.read_category(data, pos + _ENTRY_BASE_SIZE),
    }


def _parse_layout(data: bytes, layout: BarterLayout) -> list[dict]:
    entry_size = _ENTRY_BASE_SIZE + layout.category_size
    return [
        _read_entry(data, pos, span.is_material, layout)
        for span in group_spans(data, FILE_NAME, _GROUP_HEAD, entry_size)
        for pos in span.entries
    ]


def parse_bartersubgroup_records(data: bytes) -> list[dict]:
    """Every entry of the trade item list, then of the material list, in file order.

    Read with the first layout, in client order, whose lists end where the
    string table starts. Raises ValueError on a missing magic, or, naming
    where each layout broke, when none fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_layout(data, layout))
