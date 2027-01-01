"""`fairyfeedingitem.dbss`: the items a fairy can be fed and the fairy EXP one item grants.

    u32 count | count x row
    row: u32 key | u32 item_id | 4 bytes padding_08 | u64 exp

Layout 1 (clients 1346 to 3561) has a u64 `load_tick_count` after `exp`. It is
None in the records of Layout 2. `fairyfeedingitemoffset.dbss` (u32 count, then
item ID, offset and size per row) points at the bytes after each row's key.
Client 3569 has no offset file. Full layout in
docs/file-formats/dbss/fairyfeedingitem_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import parse_counted_rows


FILE_NAME = "fairyfeedingitem.dbss"
OFFSET_FILE = "fairyfeedingitemoffset.dbss"

_FIELDS = ("key", "item_id", "padding_08", "exp")
_TICK_FIELD = "load_tick_count"
_OFFSET_ROW = struct.Struct("<3I")
_OFFSET_FIELDS = ("item_id", "data_offset", "data_size")

# The offset companion addresses the payload that follows the record's key.
_KEY_PREFIX_SIZE = 4


@dataclass(frozen=True)
class FeedingItemLayout:
    """One documented row. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first. `padding_08` is struct padding between the u32 item ID and the u64 EXP: the client
# 1784 server never writes it, so the bytes are whatever the builder's stack held.
LAYOUTS = (
    FeedingItemLayout(2, struct.Struct("<II4sQ"), _FIELDS, (ClientRange(3569),)),
    FeedingItemLayout(1, struct.Struct("<II4sQQ"), (*_FIELDS, _TICK_FIELD), (ClientRange(1346, 3561),)),
)


def parse_fairyfeedingitem_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order, that fits.

    Raises ValueError, naming where each layout broke, when under none the rows
    end at the last byte of the file.
    """
    rows = parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: parse_counted_rows(data, layout.row, layout.fields, FILE_NAME)
    )
    return [{_TICK_FIELD: None, **row, "padding_08": row["padding_08"].hex()} for row in rows]


def parse_fairyfeedingitemoffset_records(data: bytes) -> list[dict]:
    """The item-keyed index into `fairyfeedingitem.dbss`.

    Raises ValueError when the rows do not end at the last byte of the file.
    """
    rows = parse_counted_rows(data, _OFFSET_ROW, _OFFSET_FIELDS, OFFSET_FILE)
    return [{**row, "record_start": row["data_offset"] - _KEY_PREFIX_SIZE} for row in rows]
