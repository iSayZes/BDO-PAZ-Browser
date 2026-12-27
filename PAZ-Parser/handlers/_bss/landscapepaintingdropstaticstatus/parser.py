"""`landscapepaintingdropstaticstatus.bss`: one row per landscape painting of the landscape painting window.

    PABR | u32 row_count | row_count x row | string table
    | u32 table_start | u32 0
    row: u8 landscape_painting_type | u32 unknown_01 | u32 name_index
    | u32 character_count | character_count x character | u32 drop_item_key
    character: character_key | u8 unknown_02 | u8 unknown_03

`name_index` points into the string table (the Korean name). In Layout 3
(client 3561 on) `character_key` is a u32 and two bytes that are always 0 end
the character, 8 bytes in all. In Layout 2 it is a u16 and the character is 4
bytes. Layout 1 (clients 3012 to 3381) is Layout 2 without `drop_item_key`,
which is None there. Layouts in docs/file-formats/bss/landscapepaintingdropstaticstatus_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_structs
from _common.pabr_strings import (
    HEADER_SIZE,
    check_rows_end,
    checked_string_table_start,
    read_string_table,
    string_at,
)
from _common.record_reader import RecordReader


FILE_NAME = "landscapepaintingdropstaticstatus.bss"
KEY_FIELD = "landscape_painting_type"

_U32 = struct.Struct("<I")
_HEAD = struct.Struct("<BII")
_HEAD_FIELDS = (KEY_FIELD, "unknown_01", "name_index")
_CHARACTER_FIELDS = ("character_key", "unknown_02", "unknown_03")


@dataclass(frozen=True)
class PaintingLayout:
    """One documented Row and Character shape. `number` is its Layout N in the doc."""

    number: int
    # character_key, unknown_02, unknown_03
    character: struct.Struct
    has_drop_item: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3561 widened character_key and added two zero bytes.
LAYOUTS = (
    PaintingLayout(3, struct.Struct("<IBB2x"), True, (ClientRange(3561),)),
    PaintingLayout(2, struct.Struct("<HBB"), True, (ClientRange(3387, 3537),)),
    PaintingLayout(1, struct.Struct("<HBB"), False, (ClientRange(3012, 3381),)),
)


def _read_row(reader: RecordReader, layout: PaintingLayout, strings: list[str]) -> dict:
    head = dict(zip(_HEAD_FIELDS, reader.unpack(_HEAD), strict=True))
    characters = read_counted_structs(
        reader, layout.character, _CHARACTER_FIELDS, f"{FILE_NAME} type {head[KEY_FIELD]} character"
    )
    drop_item_key = reader.unpack(_U32)[0] if layout.has_drop_item else None
    return {
        **head,
        "name_kr": string_at(strings, head["name_index"]),
        "character_count": len(characters),
        "characters": characters,
        "drop_item_key": drop_item_key,
    }


def parse_landscapepaintingdrop_records(data: bytes) -> list[dict]:
    """Every row in file order, with its Korean name read from the string table,
    read with the first layout, in client order, that fits.

    Raises ValueError on a bad magic or trailer, or when under every layout a
    list runs past the string table or the rows do not end where it starts.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: PaintingLayout) -> list[dict]:
    end = checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)
    reader = RecordReader(data, HEADER_SIZE - _U32.size, end, FILE_NAME)
    (row_count,) = reader.unpack(_U32)
    records = [_read_row(reader, layout, strings) for _ in range(row_count)]
    check_rows_end(data, reader.pos, f"{FILE_NAME} rows")
    return records
