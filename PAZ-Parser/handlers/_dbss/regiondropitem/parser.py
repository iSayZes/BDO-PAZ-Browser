"""`regiondropitem.dbss`: the items that drop in a region and the AP it needs, up to client 2959.

    u32 count | count x row
    row: u32 index | u16 region_key | u64 region_count
         | region_count x u16 region_key | u64 item_count
         | item_count x u32 item_key | u32 need_attack_point

`region_key` repeats the first key of the region list.
`regiondropitemoffset.dbss` (u32 count, then u16 region key, offset and size
per row) points at `index`. Full layout in
docs/file-formats/dbss/regiondropitem_dbss.md.
"""

from __future__ import annotations

import struct

from _common.counted_rows import read_counted_records, read_counted_values
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "regiondropitem.dbss"
OFFSET_FILE = "regiondropitemoffset.dbss"
KEY_FIELD = "region_key"

# u32 index | u16 region_key
_HEAD = struct.Struct("<IH")
_LIST_COUNT = struct.Struct("<Q")
_U16 = struct.Struct("<H")
_U32 = struct.Struct("<I")


def _read_row(reader: RecordReader) -> dict:
    index, region_key = reader.unpack(_HEAD)
    region_keys = read_counted_values(reader, _U16, "region", _LIST_COUNT)
    item_keys = read_counted_values(reader, _U32, "item", _LIST_COUNT)
    (need_attack_point,) = reader.unpack(_U32)
    return {
        KEY_FIELD: region_key,
        "index": index,
        "region_count": len(region_keys),
        "region_keys": region_keys,
        "item_count": len(item_keys),
        "item_keys": item_keys,
        "need_attack_point": need_attack_point,
    }


def parse_regiondropitem_records(data: bytes) -> list[dict]:
    """Every row in file order. Raises ValueError when a row runs past the file or the rows end before it."""
    return read_counted_records(data, _read_row, FILE_NAME)


def parse_regiondropitemoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
