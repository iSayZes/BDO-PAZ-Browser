"""`interiorrelationpoint.dbss`: the placement points of each furniture character.

    PABR | u32 count | count x row | u32 string_count (0) | u32 table_start | u32 0
    row: character_key | character_key_dup | matching_character_key
         | i32 matching_character_point | 14 x i32 relation points

The 14 relation points are, in order, the `RELATION_FIELDS` below.
`interiorrelationpointoffset.dbss` (PABR, key, offset, size 0) points into
a row, at `character_key_dup`. The character keys are u32 in Layout 2 (client
3561 on) and u16 in Layout 1. Layouts in
docs/file-formats/dbss/interiorrelationpoint_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, parse_pabr_offset_rows
from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "interiorrelationpoint.dbss"
OFFSET_FILE = "interiorrelationpointoffset.dbss"
KEY_FIELD = "character_key"

# The relation points in file order: the columns of the InteriorRelationPoint_Table sheet.
RELATION_FIELDS = (
    "on_dresser",
    "on_bed_side_cabinet",
    "on_wardrobe",
    "on_dining_table",
    "on_table",
    "on_chair",
    "on_sofa",
    "on_bed",
    "on_book_case",
    "on_shelf",
    "is_empty_in_front",
    "is_empty_in_back",
    "is_empty_in_left",
    "is_empty_in_right",
)
_FIELDS = (KEY_FIELD, "character_key_dup", "matching_character_key", "matching_character_point", *RELATION_FIELDS)

LAYOUTS = character_key_layouts(2, first_client=1346)


def parse_interiorrelationpoint_records(data: bytes) -> list[dict]:
    """Every row in file order.

    Raises ValueError on a missing magic, or when in neither layout the rows
    end where the string table starts.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: _read_rows(data, struct.Struct(f"<3{layout.code}i{len(RELATION_FIELDS)}i")),
    )


def _read_rows(data: bytes, row: struct.Struct) -> list[dict]:
    return [
        dict(zip(_FIELDS, row.unpack_from(data, start), strict=True))
        for start in fixed_row_offsets(data, row.size, FILE_NAME)
    ]


def parse_interiorrelationpointoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a missing magic or a count the file cannot hold."""
    return parse_pabr_offset_rows(data)
