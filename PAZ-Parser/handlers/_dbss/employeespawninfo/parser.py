"""`employeespawninfo.dbss`: hire data of the sailors in the port towns.

The main file is a u32 count and one variable-length row per sailor character:

    character_key | u32 employee_key | u32 spawn_count
    | u32 spawn_position_keys[spawn_count]
    | i64 spawn_cool_time | i64 spawn_variable_time | i64 disappear_spawn_time
    | u32 spawn_probability | u32 hire_item_key | u64 hire_item_count
    | u32 employ_success_rate
    | u64-prefixed UTF-16 accept_text_kr | u64-prefixed UTF-16 refuse_text_kr
    | u32 text_no

`employeespawninfooffset.dbss` is a bare offset table of
[character_key][u32 offset][u32 size] rows. The character key is a u32 in
both files in Layout 3 (client 3561 on) and a u16 in Layout 2 (clients 1280 to
3537). Layout 1 (clients 1267 to 1276) also has no `text_no`. Full layouts in
docs/file-formats/dbss/employeespawninfo_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "employeespawninfo.dbss"


@dataclass(frozen=True)
class RowLayout:
    """One documented Sailor Row. `number` is its Layout N in the doc."""

    number: int
    # character_key | u32 employee_key | u32 spawn_count
    head: struct.Struct
    has_text_no: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first. Client 1280 added text_no, client 3561 widened character_key.
LAYOUTS = (
    RowLayout(3, struct.Struct("<III"), True, (ClientRange(3561),)),
    RowLayout(2, struct.Struct("<HII"), True, (ClientRange(1280, 3537),)),
    RowLayout(1, struct.Struct("<HII"), False, (ClientRange(1267, 1276),)),
)

_U32 = struct.Struct("<I")
_HIRE_BLOCK = struct.Struct("<qqqIIQI")
_HIRE_FIELDS = (
    "spawn_cool_time",
    "spawn_variable_time",
    "disappear_spawn_time",
    "spawn_probability",
    "hire_item_key",
    "hire_item_count",
    "employ_success_rate",
)


def parse_employeespawninfooffset_records(data: bytes) -> list[dict]:
    return [
        {"character_key": row.entry_id, "data_offset": row.offset, "data_size": row.size}
        for row in parse_bare_offset_rows(data)
    ]


def _sailor_record(data: bytes, layout: RowLayout, offset_row: dict) -> dict:
    start = offset_row["data_offset"]
    label = f"sailor {offset_row['character_key']}"
    reader = RecordReader(data, start, start + offset_row["data_size"], label)

    character_key, employee_key, spawn_count = reader.unpack(layout.head)
    if character_key != offset_row["character_key"]:
        raise ValueError(f"{label}: row holds key {character_key}")
    spawn_position_keys = [reader.unpack(_U32)[0] for _ in range(spawn_count)]
    hire = dict(zip(_HIRE_FIELDS, reader.unpack(_HIRE_BLOCK), strict=True))
    accept_text_kr = reader.text(wide=True)
    refuse_text_kr = reader.text(wide=True)
    text_no = reader.unpack(_U32)[0] if layout.has_text_no else None
    if not reader.at_end():
        raise ValueError(f"{label}: {reader.remaining()} bytes left after the row")

    return {
        "character_key": character_key,
        "employee_key": employee_key,
        "spawn_position_keys": spawn_position_keys,
        **hire,
        "accept_text_kr": accept_text_kr,
        "refuse_text_kr": refuse_text_kr,
        "text_no": text_no,
    }


def parse_employeespawninfo_records(data: bytes, offset_data: bytes) -> list[dict]:
    """Every sailor row the offset companion points at, in its order, read
    with the first layout, in client order, that fits.

    Raises ValueError, naming where each layout broke, when none fits: a row
    lies outside the file, holds a key other than the offset row's, or does
    not end exactly at its recorded size.
    """
    offset_rows = parse_employeespawninfooffset_records(offset_data)

    def read_rows(layout: RowLayout) -> list[dict]:
        return [_sailor_record(data, layout, row) for row in offset_rows]

    return parse_with_layouts(LAYOUTS, FILE_NAME, read_rows)
