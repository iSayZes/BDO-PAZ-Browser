"""`cashproductcachedata.bss`: a fixed-size digest of every Pearl Shop product.

    PABR | u32 count | count x Row | String Table | u32 table_start | u32 0
    Row (131 bytes): u32 product_no | u32 product_no_dup | u64 unknown_08
        | i64 x 4 (unknown_10 to unknown_28) | u8 is_mall_display
        | u8 price_type | u64 price | u8 unknown_3a | u8[7] unknown_3b
        | u8 policy_able | u8 unknown_43
        | Coupon Category x 3 (coupon_category, _sub1, _sub2)
        | u8 unknown_62 | u32 offer_group | u32 display_order
        | u16 display_filter | u32 product_item_count | u32 product_item_key0
        | u8 is_random_box | u8 adult | u64 class_mask | u32 buy_condition_index
    Coupon Category (10 bytes): i16 main | i16 middle | i16 small | i16 tiny
        | u8 unknown_08 | u8 unknown_09

`buy_condition_index` points into the string table. That is Layout 1 (clients
1602 to 1945). The live client ships the file with no rows (Layout 2). Nothing in
the file names its layout, so it is read with the first layout, in client
order, that fits. Layouts in docs/file-formats/bss/cashproductcachedata_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_pabr, check_rows_end, fixed_row_offsets, read_string_table, string_at


FILE_NAME = "cashproductcachedata.bss"
KEY_FIELD = "product_no"
COUPON_CATEGORY_FIELDS = ("coupon_category", "coupon_category_sub1", "coupon_category_sub2")
# A category path field with no key.
NO_CATEGORY = -1

_COUNT_AT = 4
_HEAD = struct.Struct("<IIQqqqqBBQB7sBB")
_COUPON_CATEGORY = struct.Struct("<hhhhBB")
_TAIL = struct.Struct("<BIIHIIBBQI")
_HEAD_FIELDS = (
    KEY_FIELD, "product_no_dup", "unknown_08", "unknown_10", "unknown_18", "unknown_20", "unknown_28",
    "is_mall_display", "price_type", "price", "unknown_3a", "unknown_3b", "policy_able", "unknown_43",
)
_COUPON_CATEGORY_FIELDS = ("main", "middle", "small", "tiny", "unknown_08", "unknown_09")
_TAIL_FIELDS = (
    "unknown_62", "offer_group", "display_order", "display_filter", "product_item_count", "product_item_key0",
    "is_random_box", "adult", "class_mask", "buy_condition_index",
)
ROW_SIZE = _HEAD.size + len(COUPON_CATEGORY_FIELDS) * _COUPON_CATEGORY.size + _TAIL.size


@dataclass(frozen=True)
class TableLayout:
    """One documented layout. `number` is its Layout N in the doc."""

    number: int
    # Whether the table holds rows: Layout 2 has none.
    has_rows: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. The live client ships the table with no rows.
LAYOUTS = (
    TableLayout(2, False, (ClientRange(2352),)),
    TableLayout(1, True, (ClientRange(1602, 1945),)),
)


def parse_cashproductcachedata_records(data: bytes) -> list[dict]:
    """Every row in file order, with its purchase condition read from the
    string table, read with the first layout (in client order) that fits.

    Raises ValueError, naming where each layout broke, when none fits, and
    on a bad magic or a string that runs past the table.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_table(data, layout))


def _read_table(data: bytes, layout: TableLayout) -> list[dict]:
    if not layout.has_rows:
        return _read_empty_table(data)
    strings = read_string_table(data)
    return [_read_row(data, start, strings) for start in fixed_row_offsets(data, ROW_SIZE, FILE_NAME)]


def _read_empty_table(data: bytes) -> list[dict]:
    """No rows. Raises ValueError when the file declares any."""
    check_pabr(data, FILE_NAME)
    count = u32(data, _COUNT_AT)
    if count:
        raise ValueError(f"{FILE_NAME} declares {count} rows, but this layout has none")
    check_rows_end(data, HEADER_SIZE, f"{FILE_NAME} rows")
    read_string_table(data)
    return []


def _read_row(data: bytes, start: int, strings: list[str]) -> dict:
    head = dict(zip(_HEAD_FIELDS, _HEAD.unpack_from(data, start)))
    pos = start + _HEAD.size
    categories = {}
    for field in COUPON_CATEGORY_FIELDS:
        categories[field] = dict(zip(_COUPON_CATEGORY_FIELDS, _COUPON_CATEGORY.unpack_from(data, pos)))
        pos += _COUPON_CATEGORY.size
    tail = dict(zip(_TAIL_FIELDS, _TAIL.unpack_from(data, pos)))
    return {
        **head,
        "unknown_3b": list(head["unknown_3b"]),
        **categories,
        **tail,
        "buy_condition": string_at(strings, tail["buy_condition_index"]),
    }
