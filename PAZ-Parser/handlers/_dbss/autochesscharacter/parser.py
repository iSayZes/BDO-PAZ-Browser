"""`autochesscharacter.dbss`: the stats of the auto chess characters per grade.

The file is the grouped walk of `_common/grouped_rows.py`: a u32 group count,
then per character a u32 row count and one 46-byte row per grade.

`autochesscharacteroffset.dbss` lists the same groups:

    u32 group_count | group_count x (u16 character_index | u32 row_count
                                     | row_count x (u32 grade, u32 offset, u32 size))

Layout in docs/file-formats/dbss/autochesscharacter_dbss.md.
"""

from __future__ import annotations

import struct

from _common.counted_rows import read_counted_records, read_counted_structs
from _common.grouped_rows import parse_grouped_rows
from _common.record_reader import RecordReader


FILE_NAME = "autochesscharacter.dbss"
OFFSET_FILE = "autochesscharacteroffset.dbss"

ROW = struct.Struct("<HII3f6I")
FIELDS = (
    "character_index",
    "grade",
    "class_type",
    "add_hp",
    "lvup_add_min_hp",
    "lvup_add_max_hp",
    "add_dd",
    "lvup_add_min_dd",
    "lvup_add_max_dd",
    "add_pv",
    "lvup_add_min_pv",
    "lvup_add_max_pv",
)

_CHARACTER_INDEX = struct.Struct("<H")
_OFFSET_ROW = struct.Struct("<III")
_OFFSET_FIELDS = ("grade", "offset", "size")


def parse_autochesscharacter_records(data: bytes) -> list[dict]:
    """One record per character and grade, in file order.

    Raises ValueError when a group runs past the end of the file or bytes are
    left after the last group.
    """
    return [dict(zip(FIELDS, row, strict=True)) for _group, row in parse_grouped_rows(data, FILE_NAME, ROW)]


def _read_offset_group(reader: RecordReader) -> dict:
    (character_index,) = reader.unpack(_CHARACTER_INDEX)
    return {"character_index": character_index, "rows": read_counted_structs(reader, _OFFSET_ROW, _OFFSET_FIELDS, "rows")}


def parse_autochesscharacteroffset_records(data: bytes) -> list[dict]:
    """Every index row, in file order, with the character of its group."""
    return [
        {"character_index": group["character_index"], **row}
        for group in read_counted_records(data, _read_offset_group, OFFSET_FILE)
        for row in group["rows"]
    ]
