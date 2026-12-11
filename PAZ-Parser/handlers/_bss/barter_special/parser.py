"""`barter_special.bss`: the special barter offers, one fixed-size row each.

    PABR | u32 row_count | row_count x row | u32 0 (empty string table)
    | u32 string_table_start | u32 0
    row: u16 barter_region_key | u32 select_rate | 56-byte Exchange
         | u32 barter_sub_group | barter_category

`barter_category` is a u32 bit mask on Layout 3 (70-byte row), a u8 category
number on Layout 2 (67 bytes) and missing on Layout 1 (66 bytes), see
`_bss/barter/layouts.py`. Full layout in
docs/file-formats/bss/barter_special_bss.md. The Exchange is read by
`_bss/barter/exchange.py`.
"""

from __future__ import annotations

import struct

from _bss.barter.exchange import read_exchange
from _bss.barter.layouts import BarterLayout, barter_layouts
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, fixed_row_offsets

FILE_NAME = "barter_special.bss"
# The ranges of the doc's Versions table.
LAYOUTS = barter_layouts(
    (ClientRange(2863), ClientRange(1102, 1127)),
    (ClientRange(1690, 2855), ClientRange(1261, 1292)),
    (ClientRange(1304, 1685),),
)
# The row before barter_category.
_ROW_BASE_SIZE = 0x42
# Layout 3, the live row.
ROW_SIZE = _ROW_BASE_SIZE + LAYOUTS[0].category_size

_HEAD = struct.Struct("<HI")
_EXCHANGE = 0x06
_SUB_GROUP = struct.Struct("<I")
_SUB_GROUP_OFFSET = 0x3E


def _read_row(data: bytes, pos: int, index: int, layout: BarterLayout) -> dict:
    barter_region_key, select_rate = _HEAD.unpack_from(data, pos)
    (barter_sub_group,) = _SUB_GROUP.unpack_from(data, pos + _SUB_GROUP_OFFSET)
    return {
        "index": index,
        "barter_region_key": barter_region_key,
        "select_rate": select_rate,
        **read_exchange(data, pos + _EXCHANGE),
        "barter_sub_group": barter_sub_group,
        **layout.read_category(data, pos + _ROW_BASE_SIZE),
    }


def _parse_layout(data: bytes, layout: BarterLayout) -> list[dict]:
    row_size = _ROW_BASE_SIZE + layout.category_size
    return [
        _read_row(data, pos, (pos - HEADER_SIZE) // row_size + 1, layout)
        for pos in fixed_row_offsets(data, row_size, FILE_NAME)
    ]


def parse_barter_special_records(data: bytes) -> list[dict]:
    """Every row in file order, with `index` its place in the file from 1.

    Read with the first layout, in client order, whose rows end where the
    trailer says the string table starts. Raises ValueError on a missing
    magic, or, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_layout(data, layout))
