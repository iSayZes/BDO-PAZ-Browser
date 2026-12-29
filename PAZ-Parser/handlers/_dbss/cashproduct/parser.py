"""`cashproduct.dbss`: the Pearl Shop products, one block per product.

    u32 count | count x Block
    Block: u32 product_id | str16 x 4 (name, display name, sub name, description)
         | sale fields | str16 x 4 (sale and discount periods) | weekday flags
         | str8 x 3 (icons) | goods fields | str16 buy_condition | price fields
         | u8 is_gallery | str16 web_keyword | str16 web_hash_id

A str8 or str16 is a u64 character count, then the text. `cashproductoffset.dbss`
(u32 count, then product ID, offset and size per row) sizes the blocks.

Layout 5 (client 3561 on) is the full block. The older ones store
`show_window_character_key` as a u16. Layout 4 (clients 2794 to 3537) differs in
nothing else, Layout 3 (clients 1950 to 2783) has no web texts and Layout 2
(clients 1649 to 1945) has no `is_gallery` either. The clients those four do not
fit are read by Layout 1, which knows the product ID, the name, the shop tile and
the first item only. Every other field reads as None there.
Nothing in the file names its layout, so it is read with the first layout, in
client order, whose blocks all end at their last byte. Layouts in
docs/file-formats/dbss/cashproduct_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass
from functools import cached_property

from _common.binary import u32
from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, parse_bare_u32_offset_rows
from _common.prefixed_string import find_prefixed_ascii
from _common.record_reader import RecordReader


FILE_NAME = "cashproduct.dbss"
KEY_FIELD = "product_id"
ITEM_SLOTS = 10

_SUB_PRODUCTS = 3
_WEEKDAYS = 7
_U32 = struct.Struct("<I")

# Layout 1 finds the icon by its shape. The first item key sits this many bytes past its end.
_ITEM_KEY_GAP = 16
_MAX_ITEM_ID = 0x00FFFFFF

_TEXT_FIELDS = ("name_kr", "display_name_kr", "display_sub_name_kr", "product_desc_kr")
_SALE_FIELDS = ("display_order", "class_mask", "offer_group", "product_tag", "discount_price", "is_mall_display")
_SALE = struct.Struct("<IQIBqB")
_PERIOD_FIELDS = ("sales_start_period", "sales_end_period", "discount_start_period", "discount_end_period")
_WEEK = struct.Struct(f"<B{_WEEKDAYS}B")
_ICON_FIELDS = ("package_icon", "package_view_icon", "package_detail_icon")
_SLOTS = struct.Struct(f"<{ITEM_SLOTS}I{ITEM_SLOTS}Q")
_LIMIT_FIELDS = ("purchase_subject", "purchase_count_limit", "purchase_group_no")
_LIMIT = struct.Struct("<BII")
_SUBS = struct.Struct(f"<{_SUB_PRODUCTS}I")
_RULE_FIELDS = (
    "display_filter", "show_window_character_key", "required_challenge_key", "product_item_count", "reset_hour", "reset_type",
)
# The category paths: the first one names a tiny category too, the other two end at the small one.
_CATEGORY_KEYS = ("main", "middle", "small", "tiny")
_CATEGORIES = struct.Struct("<4h3h3h")
_SUB_COUNTS = struct.Struct(f"<{_SUB_PRODUCTS}QI")
_FLAG_FIELDS = (
    "adult", "choose_product", "event_cart_apply_type", "is_main_product", "is_useable", "special_category_type",
    "display_percent", "is_random_box",
)
_FLAGS = struct.Struct("<BHBBBBiB")
_PRICE_FIELDS = ("price_type", "price", "text_no", "guild_product", "policy_able")
_PRICE = struct.Struct("<BQIIB")
_GALLERY = struct.Struct("<B")
_WEB_FIELDS = ("web_keyword", "web_hash_id")

# Every field of a record, in file order.
_FIELDS = (
    KEY_FIELD, *_TEXT_FIELDS, *_SALE_FIELDS, *_PERIOD_FIELDS, "has_sales_day_of_week", "sales_day_of_week", *_ICON_FIELDS,
    "product_item_key", "stack_count", *_LIMIT_FIELDS, "related_product_no", *_RULE_FIELDS,
    "coupon_category", "coupon_category_sub1", "coupon_category_sub2", "sub_cash_product_no", "sub_product_item_count",
    "sub_item_count", *_FLAG_FIELDS, "buy_condition", *_PRICE_FIELDS, "is_gallery", *_WEB_FIELDS,
)


@dataclass(frozen=True)
class BlockLayout:
    """One documented block. `number` is its Layout N in the doc."""

    number: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    # `struct` code of show_window_character_key.
    character_key: str = "I"
    # Whether is_gallery follows policy_able.
    has_gallery: bool = True
    # Whether the two web strings end the block.
    has_web_page: bool = True
    # Whether every field is known, or only the ones Layout 1 finds.
    is_full: bool = True

    @cached_property
    def rules(self) -> struct.Struct:
        return struct.Struct(f"<H{self.character_key}HIIB")

    @property
    def read_block(self) -> Callable[[bytes, PabrOffsetRow], dict]:
        return self._read_full if self.is_full else _read_name_and_item

    def _read_full(self, data: bytes, row: PabrOffsetRow) -> dict:
        reader = RecordReader(data, row.offset, row.offset + row.size, f"product {row.entry_id}")
        (product_id,) = reader.unpack(_U32)
        if product_id != row.entry_id:
            raise ValueError(f"the block of product {row.entry_id} holds product {product_id}")
        record: dict = dict.fromkeys(_FIELDS)
        record[KEY_FIELD] = product_id
        record.update((name, reader.text(wide=True)) for name in _TEXT_FIELDS)
        record.update(zip(_SALE_FIELDS, reader.unpack(_SALE)))
        record.update((name, reader.text(wide=True)) for name in _PERIOD_FIELDS)
        has_days, *days = reader.unpack(_WEEK)
        record.update(has_sales_day_of_week=has_days, sales_day_of_week=days)
        record.update((name, reader.text(wide=False)) for name in _ICON_FIELDS)
        slots = reader.unpack(_SLOTS)
        record.update(product_item_key=list(slots[:ITEM_SLOTS]), stack_count=list(slots[ITEM_SLOTS:]))
        record.update(zip(_LIMIT_FIELDS, reader.unpack(_LIMIT)))
        record["related_product_no"] = list(reader.unpack(_SUBS))
        record.update(zip(_RULE_FIELDS, reader.unpack(self.rules)))
        record.update(_category_paths(reader.unpack(_CATEGORIES)))
        record["sub_cash_product_no"] = list(reader.unpack(_SUBS))
        *sub_counts, sub_total = reader.unpack(_SUB_COUNTS)
        record.update(sub_product_item_count=sub_counts, sub_item_count=sub_total)
        record.update(zip(_FLAG_FIELDS, reader.unpack(_FLAGS)))
        record["buy_condition"] = reader.text(wide=True)
        record.update(zip(_PRICE_FIELDS, reader.unpack(_PRICE)))
        if self.has_gallery:
            (record["is_gallery"],) = reader.unpack(_GALLERY)
        if self.has_web_page:
            record.update((name, reader.text(wide=True)) for name in _WEB_FIELDS)
        if not reader.at_end():
            raise ValueError(f"product {product_id} leaves {reader.remaining()} bytes of its block")
        return record


# Newest first. Layout 1 comes last: it reads the start of every block.
LAYOUTS = (
    BlockLayout(5, (ClientRange(WIDE_KEY_CLIENT),)),
    BlockLayout(4, (ClientRange(2794, LAST_NARROW_KEY_CLIENT),), character_key="H"),
    BlockLayout(3, (ClientRange(1950, 2783),), character_key="H", has_web_page=False),
    BlockLayout(2, (ClientRange(1649, 1945),), character_key="H", has_gallery=False, has_web_page=False),
    BlockLayout(1, (ClientRange(1327, 1642),), is_full=False),
)


def parse_cashproductoffset_records(data: bytes) -> list[dict]:
    """Parse the product-ID index (no PABR magic, no trailer) into plain dicts."""
    return [
        {KEY_FIELD: row.entry_id, "data_offset": row.offset, "data_size": row.size}
        for row in parse_bare_u32_offset_rows(data)
    ]


def parse_cashproduct_records(data: bytes, offset_data: bytes) -> list[dict]:
    """One record per product in index order, read with the first layout (in
    client order) whose blocks all end at their last byte.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    rows = parse_bare_u32_offset_rows(offset_data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: [layout.read_block(data, row) for row in rows])


def _category_paths(keys: tuple[int, ...]) -> dict[str, dict]:
    """The three category paths of a product. `-1` ends a path."""
    return {
        "coupon_category": dict(zip(_CATEGORY_KEYS, keys[:4])),
        "coupon_category_sub1": dict(zip(_CATEGORY_KEYS, keys[4:7])),
        "coupon_category_sub2": dict(zip(_CATEGORY_KEYS, keys[7:])),
    }


def _read_name_and_item(data: bytes, row: PabrOffsetRow) -> dict:
    """Layout 1: the product ID, the name, the shop tile and the first item. Every other field is None."""
    end = row.offset + row.size
    if end > len(data):
        raise ValueError(f"the block of product {row.entry_id} ends at {end:,} but the file is {len(data):,} bytes")
    icon = next(iter(find_prefixed_ascii(data, row.offset, end)), "")
    return {
        **dict.fromkeys(_FIELDS),
        KEY_FIELD: row.entry_id,
        "name_kr": RecordReader(data, row.offset + _U32.size, end, f"product {row.entry_id}").text(wide=True),
        "package_icon": icon,
        "product_item_key": _first_item(data, row.offset, end, icon),
    }


def _first_item(data: bytes, start: int, end: int, icon: str) -> list[int]:
    """The item key a fixed gap after the icon text, or [] when there is none."""
    if not icon:
        return []
    pos = data.find(icon.encode("ascii"), start, end) + len(icon) + _ITEM_KEY_GAP
    if pos + _U32.size > end:
        return []
    item_key = u32(data, pos)
    return [item_key] if 1 <= item_key <= _MAX_ITEM_ID else []
