"""`fusion.dbss`: the items a player can burn in a campfire, and what the fusion gives.

    u32 row_count | row_count x Row
    Row: u32 fusion_item_key | u32 fusion_group | u32 fusion_group_dup
    | u32 fusion_item_key_dup | u32 result_item_key | u32 apply_item_key
    | u32 result_need_point | u32 apply_point | str8 incineration_handler

`fusionoffset.dbss` has no `PABR` magic: a u32 count, then the u32 item key,
the u32 group, offset and size per row. Each offset points at the row start.
Layout 1 in docs/file-formats/dbss/fusion_dbss.md.
"""

from __future__ import annotations

import struct

from _common.counted_rows import parse_counted_rows, read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "fusion.dbss"
OFFSET_FILE = "fusionoffset.dbss"
KEY_FIELD = "fusion_item_key"
GROUP_FIELD = "fusion_group"

_VALUES = struct.Struct("<8I")
_VALUE_FIELDS = (
    KEY_FIELD,
    GROUP_FIELD,
    "fusion_group_dup",
    "fusion_item_key_dup",
    "result_item_key",
    "apply_item_key",
    "result_need_point",
    "apply_point",
)
_OFFSET_ROW = struct.Struct("<4I")
_OFFSET_FIELDS = (KEY_FIELD, GROUP_FIELD, "data_offset", "data_size")


def _read_row(reader: RecordReader) -> dict:
    values = dict(zip(_VALUE_FIELDS, reader.unpack(_VALUES), strict=True))
    return {**values, "incineration_handler": reader.text(wide=False)}


def parse_fusion_records(data: bytes) -> list[dict]:
    """Every row in file order.

    Raises ValueError when a row runs past the file or the rows end before it.
    """
    return read_counted_records(data, _read_row, FILE_NAME)


def parse_fusionoffset_records(data: bytes) -> list[dict]:
    """Every index row in file order. Raises ValueError when the rows do not fill the file."""
    return parse_counted_rows(data, _OFFSET_ROW, _OFFSET_FIELDS, OFFSET_FILE)
