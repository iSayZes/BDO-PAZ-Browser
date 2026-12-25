"""`skillawakeningability.dbss`: the Skill Add-on effects, one row per ability index.

    u32 count | count x Row
    Row: u32 ability_index | u32 ability_index_dup | u32 buff_id
         | str16 description_kr | u32 unknown_description_kr_00

That is Layout 2 (client 3464 on). Layout 1 (clients 1346 to 3458) stores
`buff_id` as a u16. Nothing in the file names its layout, so it is read with
the first layout, in client order, whose rows end at the last byte.
`skillawakeningabilityoffset.dbss` (u32 count, then u32 ability index, offset
and size per row) points 4 bytes into a row, at `ability_index_dup`. Layouts
in docs/file-formats/dbss/skillawakeningability_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_u32_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "skillawakeningability.dbss"
OFFSET_FILE = "skillawakeningabilityoffset.dbss"
KEY_FIELD = "ability_index"

_TAIL = struct.Struct("<I")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row head. `number` is its Layout N in the doc."""

    number: int
    head: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3464 widened buff_id from u16 to u32.
LAYOUTS = (
    RowLayout(2, struct.Struct("<3I"), (ClientRange(3464),)),
    RowLayout(1, struct.Struct("<2IH"), (ClientRange(1346, 3458),)),
)


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    ability_index, ability_index_dup, buff_id = reader.unpack(layout.head)
    description_kr = reader.text(wide=True)
    (unknown_description_kr_00,) = reader.unpack(_TAIL)
    return {
        KEY_FIELD: ability_index,
        "ability_index_dup": ability_index_dup,
        "buff_id": buff_id,
        "description_kr": description_kr,
        "unknown_description_kr_00": unknown_description_kr_00,
    }


def parse_skillawakeningability_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )


def parse_skillawakeningabilityoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_u32_offset_rows(data)
