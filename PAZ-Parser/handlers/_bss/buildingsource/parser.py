"""`buildingsource.bss`: build time and repair materials of the guild building kits.

    PABR | u32 count | count x row | u32 character count | character count x (character key, row)
    | u32 0 | u32 table_start | u32 0

A row is the kit's u32 item key twice, the character key it builds, a u32
build time, a u8 work animation, three u64-counted lists (u32 repair item
keys, i64 repair item counts, then after a u64 repair time the u32 repair
percents) and a u32-counted list of source items. The rows after the character
count are the same rows for buildings keyed by a character instead of an item.
Both the source items and those rows are empty on every client I have. A
character key is a u32 in Layout 2 (client 3561 on) and a u16 in Layout 1.
Layouts in docs/file-formats/bss/buildingsource_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import check_rows_end, checked_string_table_start
from _common.record_reader import RecordReader


FILE_NAME = "buildingsource.bss"
COUNT_OFFSET = 4

LAYOUTS = character_key_layouts(2, first_client=1602)

_COUNT = struct.Struct("<Q")
_U32 = struct.Struct("<I")
_I64 = struct.Struct("<q")
_REPAIR_TIME = struct.Struct("<Q")
_SOURCE_ITEM = struct.Struct("<Ii")


def parse_buildingsource_records(data: bytes) -> list[dict]:
    """Every building kit row in file order, then the rows keyed by a character.

    `source_character_key` is that key, None on the building kit rows. Raises
    ValueError on a bad magic or trailer, or when in neither layout the rows
    end where the string table starts.
    """
    rows_end = checked_string_table_start(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, rows_end, layout.code))


def _read_rows(data: bytes, rows_end: int, key_code: str) -> list[dict]:
    # item_key, item_key_dup, character_key, build_time, work_ani_type
    head = struct.Struct(f"<II{key_code}IB")
    character_key = struct.Struct(f"<{key_code}")
    reader = RecordReader(data, COUNT_OFFSET, rows_end, FILE_NAME)
    (count,) = reader.unpack(_U32)
    item_rows = [{"source_character_key": None, **_read_row(reader, head)} for _ in range(count)]
    (character_count,) = reader.unpack(_U32)
    character_rows = [
        {"source_character_key": reader.unpack(character_key)[0], **_read_row(reader, head)}
        for _ in range(character_count)
    ]
    check_rows_end(data, reader.pos, f"{FILE_NAME} rows")
    return item_rows + character_rows


def _read_list(reader: RecordReader, item: struct.Struct, what: str) -> list[int]:
    (count,) = reader.unpack(_COUNT)
    if count * item.size > reader.remaining():
        raise ValueError(f"list of {count:,} {what} runs past the rows of {FILE_NAME}")
    return [reader.unpack(item)[0] for _ in range(count)]


def _read_row(reader: RecordReader, head: struct.Struct) -> dict:
    item_key, item_key_dup, character_key, build_time, work_ani_type = reader.unpack(head)
    repair_item_keys = _read_list(reader, _U32, "repair item keys")
    repair_item_counts = _read_list(reader, _I64, "repair item counts")
    (repair_time,) = reader.unpack(_REPAIR_TIME)
    repair_percents = _read_list(reader, _U32, "repair percents")
    (source_item_count,) = reader.unpack(_U32)
    source_items = [reader.unpack(_SOURCE_ITEM) for _ in range(source_item_count)]
    return {
        "item_key": item_key,
        "item_key_dup": item_key_dup,
        "character_key": character_key,
        "build_time": build_time,
        "work_ani_type": work_ani_type,
        "repair_item_keys_count": len(repair_item_keys),
        "repair_item_keys": repair_item_keys,
        "repair_item_counts_count": len(repair_item_counts),
        "repair_item_counts": repair_item_counts,
        "repair_time": repair_time,
        "repair_percents_count": len(repair_percents),
        "repair_percents": repair_percents,
        "source_items": [{"item_key": key, "count": item_count} for key, item_count in source_items],
    }
