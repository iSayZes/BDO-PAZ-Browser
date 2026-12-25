"""`buildingupgrade.dbss`: what a placed siege building upgrades into and the items it takes.

    PABR | u32 count | count x row | u32 0 | u32 table_start | u32 0

A row is a character key, a u32 upgrade time, an i32 upgrade level, the
character key it becomes and a u32-counted list of (u32 item key, i64
count) pairs. The rows end where the empty PABR string table starts.
`buildingupgradeoffset.dbss` points at each row's key. Both character
keys are u32 in Layout 2 (client 3561 on) and u16 in Layout 1. Layouts in
docs/file-formats/dbss/buildingupgrade_dbss.md.
"""

from __future__ import annotations

import struct

from _common.binary import u32
from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start
from _common.record_reader import RecordReader


FILE_NAME = "buildingupgrade.dbss"
OFFSET_FILE = "buildingupgradeoffset.dbss"
COUNT_OFFSET = 4

LAYOUTS = character_key_layouts(2, first_client=1276)

# item_key, count
_SOURCE_ITEM = struct.Struct("<Iq")


def parse_buildingupgrade_records(data: bytes) -> list[dict]:
    """Every upgrade row, in file order.

    Raises ValueError on a bad magic or trailer, or when in neither layout the
    rows end where the string table starts.
    """
    rows_end = checked_string_table_start(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, rows_end, layout.code))


def _read_rows(data: bytes, rows_end: int, key_code: str) -> list[dict]:
    # character_key, upgrade_time, upgrade_level, target_character_key, item_count
    head = struct.Struct(f"<{key_code}Ii{key_code}I")
    count = u32(data, COUNT_OFFSET)
    reader = RecordReader(data, HEADER_SIZE, rows_end, FILE_NAME)
    records = [_read_row(reader, head) for _ in range(count)]
    check_rows_end(data, reader.pos, f"{FILE_NAME} rows")
    return records


def _read_row(reader: RecordReader, head: struct.Struct) -> dict:
    character_key, upgrade_time, upgrade_level, target_character_key, item_count = reader.unpack(head)
    if item_count * _SOURCE_ITEM.size > reader.remaining():
        raise ValueError(f"list of {item_count:,} source items runs past the rows of {FILE_NAME}")
    items = [
        {"item_key": item_key, "count": count}
        for item_key, count in (reader.unpack(_SOURCE_ITEM) for _ in range(item_count))
    ]
    return {
        "character_key": character_key,
        "upgrade_time": upgrade_time,
        "upgrade_level": upgrade_level,
        "target_character_key": target_character_key,
        "item_count": item_count,
        "items": items,
    }
