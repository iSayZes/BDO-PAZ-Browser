"""`itemscore.dbss`: the items that add Shadow Arena rank points.

    u32 count | count x row

    Layout 2: u32 item_key | u32 item_key_dup | u32 add_rank_point
              | u32 add_rank_point_rate
    Layout 1: u32 item_key | u32 add_rank_point | u32 add_rank_point_rate

A row's size follows from the count and the file size, so each file fits one
layout. `itemscoreoffset.dbss` (u32 count, then u32 key, offset and size per
row) points at the last 12 bytes of a row in both. Layouts in
docs/file-formats/dbss/itemscore_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import parse_counted_rows


FILE_NAME = "itemscore.dbss"
KEY_FIELD = "item_key"

_POINT_FIELDS = ("add_rank_point", "add_rank_point_rate")


@dataclass(frozen=True)
class ItemScoreLayout:
    """One documented row. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first. Client 1346 put the key in front of each row a second time.
LAYOUTS = (
    ItemScoreLayout(2, struct.Struct("<4I"), (KEY_FIELD, "item_key_dup", *_POINT_FIELDS), (ClientRange(1346, 2919),)),
    ItemScoreLayout(1, struct.Struct("<3I"), (KEY_FIELD, *_POINT_FIELDS), (ClientRange(1304, 1341),)),
)


def parse_itemscore_records(data: bytes) -> list[dict]:
    """Every item, in file order. Raises ValueError when the count fits no layout's row size."""
    return parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: parse_counted_rows(data, layout.row, layout.fields, FILE_NAME)
    )
