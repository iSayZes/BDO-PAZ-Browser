"""`cashproductcachedata.bss`: a fixed-size digest of every Pearl Shop product.

    PABR | u32 count | count x Row | String Table | u32 table_start | u32 0
    Row (132 bytes): u32 product_no | u32 product_no_dup | i64 discount_price
        | i64 start_sell_time | i64 end_sell_time | i64 start_discount_time
        | i64 end_discount_time | u8 is_mall_display | u8 price_type | u64 price
        | u8 has_sales_day_of_week | u8[7] sales_day_of_week | u8 policy_able | u8 is_gallery
        | u8 is_main_product
        | Coupon Category x 3 (coupon_category, _sub1, _sub2)
        | u8 product_tag | u32 offer_group | u32 display_order
        | u16 display_filter | u32 product_item_count | u32 product_item_key0
        | u8 is_random_box | u8 adult | u64 class_mask | u32 buy_condition_index
    Coupon Category (10 bytes): i16 main | i16 middle | i16 small | i16 tiny
        | u8 unknown_08 | u8 padding_09

`buy_condition_index` points into the string table. That is Layout 5 (clients
1950 to 2347). The older rows lack fields, which read as None:

    Layout 4 (1602 to 1945, 131 bytes): no is_gallery
    Layout 3 (1346 to 1598, 130 bytes): nor policy_able
    Layout 2 (1327 to 1341, 122 bytes): nor has_sales_day_of_week and sales_day_of_week
    Layout 1 (1286 to 1324, 118 bytes): u16 product_no and product_no_dup

The live client ships the file with no rows (Layout 6). Nothing in the file
names its layout, so it is read with the first layout, in client order, that
fits. Layouts in docs/file-formats/bss/cashproductcachedata_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from functools import cached_property

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_pabr, check_rows_end, fixed_row_offsets, read_string_table, string_at


FILE_NAME = "cashproductcachedata.bss"
KEY_FIELD = "product_no"
COUPON_CATEGORY_FIELDS = ("coupon_category", "coupon_category_sub1", "coupon_category_sub2")
# A category path field with no key.
NO_CATEGORY = -1

_COUNT_AT = 4
_COUPON_CATEGORY = struct.Struct("<hhhhBB")
_TAIL = struct.Struct("<BIIHIIBBQI")
# The row up to its category paths: each field and its `struct` format, as Layout 5 stores them.
_HEAD_FIELDS = (
    (KEY_FIELD, "I"), ("product_no_dup", "I"), ("discount_price", "q"), ("start_sell_time", "q"),
    ("end_sell_time", "q"), ("start_discount_time", "q"), ("end_discount_time", "q"), ("is_mall_display", "B"),
    ("price_type", "B"), ("price", "Q"), ("has_sales_day_of_week", "B"), ("sales_day_of_week", "7s"), ("policy_able", "B"),
    ("is_gallery", "B"), ("is_main_product", "B"),
)
_COUPON_CATEGORY_FIELDS = ("main", "middle", "small", "tiny", "unknown_08", "padding_09")
_TAIL_FIELDS = (
    "product_tag", "offer_group", "display_order", "display_filter", "product_item_count", "product_item_key0",
    "is_random_box", "adult", "class_mask", "buy_condition_index",
)
_NARROW_KEYS = {KEY_FIELD: "H", "product_no_dup": "H"}


@dataclass(frozen=True)
class TableLayout:
    """One documented layout. `number` is its Layout N in the doc."""

    number: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    # Whether the table holds rows: Layout 6 has none.
    has_rows: bool = True
    # Head fields the row lacks, and whether the two product numbers are u16.
    missing: frozenset[str] = frozenset()
    has_narrow_keys: bool = False

    @cached_property
    def head_fields(self) -> tuple[str, ...]:
        return tuple(name for name, _ in _HEAD_FIELDS if name not in self.missing)

    @cached_property
    def head(self) -> struct.Struct:
        narrow = _NARROW_KEYS if self.has_narrow_keys else {}
        return struct.Struct("<" + "".join(narrow.get(name, fmt) for name, fmt in _HEAD_FIELDS if name not in self.missing))

    @property
    def row_size(self) -> int:
        return self.head.size + len(COUPON_CATEGORY_FIELDS) * _COUPON_CATEGORY.size + _TAIL.size


_BEFORE_1950 = frozenset({"is_gallery"})
_BEFORE_1602 = _BEFORE_1950 | {"policy_able"}
_BEFORE_1346 = _BEFORE_1602 | {"has_sales_day_of_week", "sales_day_of_week"}

# Newest first. The live client ships the table with no rows.
LAYOUTS = (
    TableLayout(6, (ClientRange(2352),), has_rows=False),
    TableLayout(5, (ClientRange(1950, 2347),)),
    TableLayout(4, (ClientRange(1602, 1945),), missing=_BEFORE_1950),
    TableLayout(3, (ClientRange(1346, 1598),), missing=_BEFORE_1602),
    TableLayout(2, (ClientRange(1327, 1341),), missing=_BEFORE_1346),
    TableLayout(1, (ClientRange(1286, 1324),), missing=_BEFORE_1346, has_narrow_keys=True),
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
    return [_read_row(data, start, strings, layout) for start in fixed_row_offsets(data, layout.row_size, FILE_NAME)]


def _read_empty_table(data: bytes) -> list[dict]:
    """No rows. Raises ValueError when the file declares any."""
    check_pabr(data, FILE_NAME)
    count = u32(data, _COUNT_AT)
    if count:
        raise ValueError(f"{FILE_NAME} declares {count} rows, but this layout has none")
    check_rows_end(data, HEADER_SIZE, f"{FILE_NAME} rows")
    read_string_table(data)
    return []


def _read_row(data: bytes, start: int, strings: list[str], layout: TableLayout) -> dict:
    head = dict.fromkeys(name for name, _ in _HEAD_FIELDS) | dict(
        zip(layout.head_fields, layout.head.unpack_from(data, start), strict=True)
    )
    pos = start + layout.head.size
    categories = {}
    for field in COUPON_CATEGORY_FIELDS:
        categories[field] = dict(zip(_COUPON_CATEGORY_FIELDS, _COUPON_CATEGORY.unpack_from(data, pos)))
        pos += _COUPON_CATEGORY.size
    tail = dict(zip(_TAIL_FIELDS, _TAIL.unpack_from(data, pos)))
    return {
        **head,
        "sales_day_of_week": None if head["sales_day_of_week"] is None else list(head["sales_day_of_week"]),
        **categories,
        **tail,
        "buy_condition": string_at(strings, tail["buy_condition_index"]),
    }
