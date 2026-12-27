"""`instancefieldcommon.bss`: the entry limits of an instance type and mode.

    PABR | u32 record_count | record_count x Row
    | u32 camo_disable_count | u16[camo_disable_count] camo_disable_instance_types
    | String Table | u32 string_table_start | u32 0
    Row: u16 instance_mode | u16 instance_type | u32 limited_character_level
         | u16 limited_quest_group | u16 limited_quest_id | u32 limited_quest_string

`limited_quest_string` indexes the string table (the Korean limit message).
Layout 1 (clients 1421 to 1453) has no camouflage list. Layouts in
docs/file-formats/bss/instancefieldcommon_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from typing import Any

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.inline_text import decode_inline_text
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "instancefieldcommon.bss"
_COUNT_OFFSET = 4

_ROW = struct.Struct("<HHIHHI")
_ROW_FIELDS = (
    "instance_mode",
    "instance_type",
    "limited_character_level",
    "limited_quest_group",
    "limited_quest_id",
    "limited_quest_string",
)
_U32 = struct.Struct("<I")


@dataclass(frozen=True)
class CommonLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    has_camo_disable_list: bool
    # The doc's Versions table. The ranges only order the tries.
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    CommonLayout(2, True, (ClientRange(1459),)),
    CommonLayout(1, False, (ClientRange(1421, 1453),)),
)


def _read_row(reader: RecordReader, strings: list[str]) -> dict[str, Any]:
    record: dict[str, Any] = dict(zip(_ROW_FIELDS, reader.unpack(_ROW), strict=True))
    text = decode_inline_text(string_at(strings, record["limited_quest_string"]))
    return {**record, "limited_quest_text_kr": text}


def _read_camo_disable_types(reader: RecordReader) -> list[int]:
    (count,) = reader.unpack(_U32)
    return list(reader.unpack(struct.Struct(f"<{count}H")))


def _parse(data: bytes, end: int, strings: list[str], layout: CommonLayout) -> list[dict[str, Any]]:
    reader = RecordReader(data, HEADER_SIZE, end, FILE_NAME)
    rows = [_read_row(reader, strings) for _ in range(u32(data, _COUNT_OFFSET))]
    camo_disable_types = _read_camo_disable_types(reader) if layout.has_camo_disable_list else None
    check_rows_end(data, reader.pos, f"{FILE_NAME} values")
    return [{**row, "camo_disable_instance_types": camo_disable_types} for row in rows]


def parse_instancefieldcommon_records(data: bytes) -> list[dict[str, Any]]:
    """Every row in file order, with its limit message and the file's camouflage list
    (None on a layout without it).

    Raises ValueError on a missing magic, or, naming where each layout broke,
    when no layout ends where the string table starts.
    """
    end = checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse(data, end, strings, layout))
