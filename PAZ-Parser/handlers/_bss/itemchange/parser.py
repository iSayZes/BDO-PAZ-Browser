"""`itemchange.bss`: the Change Item conversions, an armor item to its costume.

    PABR | u32 row_count | row_count x 16-byte Row | String Table
    | u32 table_start | u32 0
    Row: u16 key | u16 key_dup | u32 from_item_key | u32 to_item_key | i32 type

Both item keys are packed (`enchant_level << 24 | item_id`). That is Layout 2
(client 805 on). Layout 1 (clients 435 to 794) is the row count and the same
rows without the PABR frame. Layouts in
docs/file-formats/bss/itemchange_bss.md.
"""

from __future__ import annotations

import struct

from _common.client_versions import parse_with_layouts
from _common.pabr_frame import frame_layouts, read_framed_records
from _common.record_reader import RecordReader


FILE_NAME = "itemchange.bss"
KEY_FIELD = "key"

LAYOUTS = frame_layouts(first_client=435)

_ROW = struct.Struct("<HHIIi")
_FIELDS = (KEY_FIELD, "key_dup", "from_item_key", "to_item_key", "type")


def _read_row(reader: RecordReader) -> dict:
    return dict(zip(_FIELDS, reader.unpack(_ROW), strict=True))


def parse_itemchange_records(data: bytes) -> list[dict]:
    """Every row in file order.

    Raises ValueError when under neither layout the rows end where the string
    table or the file does.
    """
    return parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: read_framed_records(data, _read_row, FILE_NAME, layout.is_pabr)
    )
