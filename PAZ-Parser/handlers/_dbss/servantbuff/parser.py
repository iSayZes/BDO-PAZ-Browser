"""`servantbuff.dbss`: Horse Communion actions, one variable-size record per key.

    u32 count | count x Record, back to back up to EOF
    Record: u32 key | u32 key_dup | str16 condition | str8 action_name
            | u32 action_hash | str8 servant_action_name
            | u32 servant_action_hash | u16 skill_no

That is Layout 2 (client 3464 on). Layout 1 (clients 1346 to 3458) stores
both keys as u16, and its `servantbuffoffset.dbss` rows hold a u16 key (10
bytes instead of 12). Nothing in either file names its layout, so each is
read with the first layout, in client order, that reads it to the last byte.
Full layout in docs/file-formats/dbss/servantbuff_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _common.client_versions import ClientRange, client_order
from _common.counted_rows import COUNT_SIZE
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows, parse_bare_u32_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "servantbuff.dbss"
OFFSET_FILE = "servantbuffoffset.dbss"

_COUNT = struct.Struct("<I")
_HASH = struct.Struct("<I")
_SKILL_NO = struct.Struct("<H")


@dataclass(frozen=True)
class KeyLayout:
    """One documented key width. `number` is its Layout N in the doc."""

    number: int
    # key | key_dup
    keys: struct.Struct
    offset_rows: Callable[[bytes], list[PabrOffsetRow]]
    offset_row_size: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3464 widened both keys and the index key from u16 to u32.
LAYOUTS = (
    KeyLayout(2, struct.Struct("<II"), parse_bare_u32_offset_rows, 12, (ClientRange(3464),)),
    KeyLayout(1, struct.Struct("<HH"), parse_bare_offset_rows, 10, (ClientRange(1346, 3458),)),
)


def _parse_record(reader: RecordReader, layout: KeyLayout, index: int) -> dict:
    key, key_dup = reader.unpack(layout.keys)
    if key_dup != key:
        raise ValueError(f"{FILE_NAME} record {index} repeats key {key_dup}, expected {key}")
    condition = reader.text(wide=True)
    action_name = reader.text(wide=False)
    (action_hash,) = reader.unpack(_HASH)
    servant_action_name = reader.text(wide=False)
    (servant_action_hash,) = reader.unpack(_HASH)
    (skill_no,) = reader.unpack(_SKILL_NO)
    return {
        "key": key,
        "condition": condition,
        "action_name": action_name,
        "action_hash": action_hash,
        "servant_action_name": servant_action_name,
        "servant_action_hash": servant_action_hash,
        "skill_no": skill_no,
    }


def _parse_layout(data: bytes, layout: KeyLayout) -> list[dict]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    (count,) = reader.unpack(_COUNT)
    records = [_parse_record(reader, layout, index) for index in range(count)]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME}: {reader.remaining():,} bytes follow record {count}")
    return records


def _fits_no_layout(file_name: str, breaks: list[str]) -> ValueError:
    return ValueError(f"{file_name} fits no known layout ({'; '.join(breaks)})")


def parse_servantbuff_records(data: bytes) -> list[dict]:
    """Every record in file order, read with the first layout (in client order)
    that reads the file to its last byte.

    Raises ValueError, naming where each layout broke, when none fits: a
    record runs past the file, a `key_dup` differs from its `key`, or bytes
    follow the last declared record.
    """
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return _parse_layout(data, layout)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise _fits_no_layout(FILE_NAME, breaks)


def parse_servantbuffoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row, read with the first layout (in client order) whose rows end at the last byte.

    Raises ValueError when no layout's rows fill the file.
    """
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            rows = layout.offset_rows(data)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
            continue
        rows_end = COUNT_SIZE + len(rows) * layout.offset_row_size
        if rows_end == len(data):
            return rows
        breaks.append(f"Layout {layout.number}: rows end at 0x{rows_end:X}, the file at 0x{len(data):X}")
    raise _fits_no_layout(OFFSET_FILE, breaks)


def servant_buff_skills(data: bytes | None) -> dict[int, int]:
    """Buff key -> `skill_no`, or an empty map without the file."""
    if data is None:
        return {}
    return {record["key"]: record["skill_no"] for record in parse_servantbuff_records(data)}
