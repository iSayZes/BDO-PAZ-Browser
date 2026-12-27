"""`cashchoose.dbss`: the Pearl Shop choice packs, the products a buyer picks from.

    u32 count | count x row
    row: u16 choose_key | u32 choose_count | u8 is_choose_duplicate
         | u32[10] include_product_no | u64[10] stack_count
         | str8 display_icon_path | u32 choose_cash_count

`cashchooseoffset.dbss` (u32 count, then u16 key, u32 offset and u32 size per
row, no PABR magic) points at the row start. That is Layout 3 (client 1590
on). Layout 2 has no `display_icon_path`, and Layout 1 also stores the product
IDs as u16. Layouts in docs/file-formats/dbss/cashchoose_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "cashchoose.dbss"
OFFSET_FILE = "cashchooseoffset.dbss"
KEY_FIELD = "choose_key"
# Product slots per pack: IncludeProductNo0 to IncludeProductNo9.
PRODUCT_SLOTS = 10

_HEAD = struct.Struct("<HIB")
_PRODUCTS = struct.Struct(f"<{PRODUCT_SLOTS}I")
_PRODUCTS_LAYOUT_1 = struct.Struct(f"<{PRODUCT_SLOTS}H")
_STACKS = struct.Struct(f"<{PRODUCT_SLOTS}Q")
_U32 = struct.Struct("<I")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    products: struct.Struct = _PRODUCTS
    has_icon_path: bool = False


# Newest first.
LAYOUTS = (
    RowLayout(3, (ClientRange(1590),), has_icon_path=True),
    RowLayout(2, (ClientRange(1327, 1587),)),
    RowLayout(1, (ClientRange(1286, 1324),), products=_PRODUCTS_LAYOUT_1),
)


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    choose_key, choose_count, is_choose_duplicate = reader.unpack(_HEAD)
    include_product_no = list(reader.unpack(layout.products))
    stack_count = list(reader.unpack(_STACKS))
    display_icon_path = reader.text(wide=False) if layout.has_icon_path else None
    (choose_cash_count,) = reader.unpack(_U32)
    return {
        KEY_FIELD: choose_key,
        "choose_count": choose_count,
        "is_choose_duplicate": is_choose_duplicate,
        "include_product_no": include_product_no,
        "stack_count": stack_count,
        "display_icon_path": display_icon_path,
        "choose_cash_count": choose_cash_count,
    }


def parse_cashchoose_records(data: bytes) -> list[dict]:
    """Every choice pack in file order. `display_icon_path` is None on a layout without it.

    Raises ValueError when no layout ends its rows at the last byte.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )


def parse_cashchooseoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row: choose key, row offset and row size. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
