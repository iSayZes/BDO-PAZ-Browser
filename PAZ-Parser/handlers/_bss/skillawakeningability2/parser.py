"""`skillawakeningability2.bss`: the Skill Add-on options each skill offers.

    PABR | u32 row_count | row_count x Row | string table | u32 table_start | u32 0
    Row: u16 skill_no | u16 skill_no_dup | u64 ability_count
         | ability_count x u32 ability_indexes

`ability_indexes` are `skillawakeningability.dbss` ability indexes, in the
order the Skill Add-on window lists them. That is Layout 2 (client 805 on).
Layout 1 (clients 435 to 794) is the row count and the same rows without the
PABR frame. Layouts in docs/file-formats/bss/skillawakeningability2_bss.md.
"""

from __future__ import annotations

import struct

from _common.client_versions import parse_with_layouts
from _common.pabr_frame import frame_layouts, read_framed_records
from _common.pabr_strings import U32_SIZE
from _common.record_reader import RecordReader


FILE_NAME = "skillawakeningability2.bss"
KEY_FIELD = "skill_no"

LAYOUTS = frame_layouts(first_client=435)

_HEAD = struct.Struct("<HHQ")


def _read_row(reader: RecordReader) -> dict:
    skill_no, skill_no_dup, ability_count = reader.unpack(_HEAD)
    if ability_count * U32_SIZE > reader.remaining():
        raise ValueError(f"{FILE_NAME} skill {skill_no} declares {ability_count:,} ability indexes past the rows")
    ability_indexes = list(reader.unpack(struct.Struct(f"<{ability_count}I")))
    return {
        KEY_FIELD: skill_no,
        "skill_no_dup": skill_no_dup,
        "ability_count": ability_count,
        "ability_indexes": ability_indexes,
    }


def parse_skillawakeningability2_records(data: bytes) -> list[dict]:
    """Every skill row in file order.

    Raises ValueError when under neither layout the rows end where the string
    table or the file does.
    """
    return parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: read_framed_records(data, _read_row, FILE_NAME, layout.is_pabr)
    )
