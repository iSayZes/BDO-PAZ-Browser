"""`cashitemmarketsetting.dbss`: the Central Market price settings of Pearl Shop items.

A `PABR` table of 46-byte rows with an empty string table:

    u32 item_id | u64 base_price_for_item_market | u64 its copy
    | u32 maxest_percent_for_item_market | u32 its copy
    | u32 minest_percent_for_item_market | u32 its copy
    | u16 max_register_count_for_item_market | i64 its copy

`cashitemmarketsettingoffset.dbss` (the `PABR` u32 index of `skilloffset.dbss`)
points 4 bytes into each row, past its `item_id`, and stores size `0`. That is
Layout 2 (client 1346 on), which needs no index. The 42-byte rows of Layout 1
have no `item_id`, so it comes from the index, which points at the row start.
Layouts in docs/file-formats/dbss/cashitemmarketsetting_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Sequence
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, parse_pabr_u32_offset_rows
from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "cashitemmarketsetting.dbss"
OFFSET_FILE = "cashitemmarketsettingoffset.dbss"
KEY_FIELD = "item_id"

_FIELDS = (
    "base_price_for_item_market",
    "base_price_for_item_market_dup",
    "maxest_percent_for_item_market",
    "maxest_percent_for_item_market_dup",
    "minest_percent_for_item_market",
    "minest_percent_for_item_market_dup",
    "max_register_count_for_item_market",
    "max_register_count_for_item_market_dup",
)


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # item_id when the layout has it, then `_FIELDS`.
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    has_item_id: bool = True


# Newest first.
LAYOUTS = (
    RowLayout(2, struct.Struct("<IQQIIIIHq"), (ClientRange(1346),)),
    RowLayout(1, struct.Struct("<QQIIIIHq"), (ClientRange(1250, 1341),), has_item_id=False),
)


def parse_cashitemmarketsetting_records(data: bytes, index: bytes | None = None) -> list[dict]:
    """Every row, in file order.

    `index` is `cashitemmarketsettingoffset.dbss`, which names the item of a
    Layout 1 row. Without it `item_id` is None there. Raises ValueError on a
    missing magic, or when under no layout the rows end where the string table starts.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout, index))


def _read_rows(data: bytes, layout: RowLayout, index: bytes | None) -> list[dict]:
    starts = fixed_row_offsets(data, layout.row.size, FILE_NAME)
    rows = [layout.row.unpack_from(data, start) for start in starts]
    if layout.has_item_id:
        return [_record(item_id, values) for item_id, *values in rows]
    item_ids = _item_ids_by_start(index)
    return [_record(item_ids.get(start), values) for start, values in zip(starts, rows, strict=True)]


def _record(item_id: int | None, values: Sequence[int]) -> dict:
    return {KEY_FIELD: item_id, **dict(zip(_FIELDS, values, strict=True))}


def _item_ids_by_start(index: bytes | None) -> dict[int, int]:
    """Item ID per Layout 1 row start, empty without the index."""
    if index is None:
        return {}
    return {row.offset: row.entry_id for row in parse_cashitemmarketsettingoffset_rows(index)}


def parse_cashitemmarketsettingoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row: item ID, the offset of the row's `base_price_for_item_market`, and size `0`.

    Raises ValueError on a missing magic or a count the file cannot hold.
    """
    return parse_pabr_u32_offset_rows(data)
