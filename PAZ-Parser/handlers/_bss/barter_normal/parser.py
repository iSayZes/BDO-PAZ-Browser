"""`barter_normal.bss`: the barter slots of each barter region, a trade item list and a material list.

    PABR | u32 region_count | region_count x region
    | u32 material_region_count | material_region_count x region
    | u32 0 (empty string table) | u32 string_table_start | u32 0
    region: u16 region_key | u32 entry_count | entry_count x entry
    entry: u16 barter_region_key | u32 select_rate | 56-byte Exchange
           | u32 barter_sub_group | barter_category

`barter_category` is a u32 bit mask on Layout 3 (70-byte entry), a u8
category number on Layout 2 (67 bytes) and missing on Layout 1 (66 bytes),
see `_bss/barter/layouts.py`. An entry with a `barter_sub_group` names a
`bartersubgroup.bss` group of the same list and leaves its own Exchange zero.
Full layout in docs/file-formats/bss/barter_normal_bss.md. The Exchange is
read by `_bss/barter/exchange.py`, the two lists by `_bss/barter/group_lists.py`.
"""

from __future__ import annotations

import struct

from _bss.barter.exchange import read_exchange
from _bss.barter.group_lists import GroupSpan, group_spans
from _bss.barter.layouts import GROUP_LIST_LAYOUTS, BarterLayout
from _common.client_versions import parse_with_layouts

FILE_NAME = "barter_normal.bss"
LAYOUTS = GROUP_LIST_LAYOUTS
# The entry before barter_category.
_ENTRY_BASE_SIZE = 0x42
# Layout 3, the live entry.
ENTRY_SIZE = _ENTRY_BASE_SIZE + LAYOUTS[0].category_size

# A region's head: its key, then its entry count.
_REGION_HEAD = struct.Struct("<HI")
_HEAD = struct.Struct("<HI")
_EXCHANGE = 0x06
_SUB_GROUP = struct.Struct("<I")
_SUB_GROUP_OFFSET = 0x3E


def _read_entry(data: bytes, pos: int, span: GroupSpan, slot: int, layout: BarterLayout) -> dict:
    barter_region_key, select_rate = _HEAD.unpack_from(data, pos)
    (barter_sub_group,) = _SUB_GROUP.unpack_from(data, pos + _SUB_GROUP_OFFSET)
    (region_key,) = span.head
    return {
        "region_key": region_key,
        "is_material": span.is_material,
        "slot": slot,
        "barter_region_key": barter_region_key,
        "select_rate": select_rate,
        **read_exchange(data, pos + _EXCHANGE),
        "barter_sub_group": barter_sub_group,
        **layout.read_category(data, pos + _ENTRY_BASE_SIZE),
    }


def _parse_layout(data: bytes, layout: BarterLayout) -> list[dict]:
    entry_size = _ENTRY_BASE_SIZE + layout.category_size
    return [
        _read_entry(data, pos, span, slot, layout)
        for span in group_spans(data, FILE_NAME, _REGION_HEAD, entry_size)
        for slot, pos in enumerate(span.entries, start=1)
    ]


def parse_barter_normal_records(data: bytes) -> list[dict]:
    """Every entry of the trade item list, then of the material list, in file order.

    `slot` is the entry's place in its region, from 1. Read with the first
    layout, in client order, whose lists end where the string table starts.
    Raises ValueError on a missing magic, or, naming where each layout broke,
    when none fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_layout(data, layout))
