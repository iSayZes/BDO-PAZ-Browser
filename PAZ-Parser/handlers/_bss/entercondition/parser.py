"""`entercondition.bss`: the entry conditions of each level (client 3537 on).

    PABR | u32 condition_count | condition_count x (u32 key, u32 unknown_04, u32 script_ref)
         | u32 group_count | group_count x (u32 count, count x Level)
         | string table | u32 table_start | u32 0
    Level: i32 level | u8 group | u32 unknown_05 | u32 key_count | key_count x u32 condition_key

Full layout in docs/file-formats/bss/entercondition_bss.md.
"""

from __future__ import annotations

import struct

from _common.pabr_strings import checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "entercondition.bss"
_FIRST_FIELD = 0x04
_U32 = struct.Struct("<I")
_CONDITION = struct.Struct("<III")
_LEVEL = struct.Struct("<iBII")


def _u32(reader: RecordReader) -> int:
    return reader.unpack(_U32)[0]


def _condition(reader: RecordReader, strings: list[str]) -> dict:
    key, unknown_04, script_ref = reader.unpack(_CONDITION)
    return {"key": key, "unknown_04": unknown_04, "script": string_at(strings, script_ref).strip()}


def _level(reader: RecordReader, conditions: dict[int, dict]) -> dict:
    level, group, unknown_05, key_count = reader.unpack(_LEVEL)
    keys = [_u32(reader) for _ in range(key_count)]
    return {
        "group": group,
        "level": level,
        "unknown_05": unknown_05,
        "condition_keys": keys,
        "conditions": [conditions[key] for key in keys if key in conditions],
    }


def parse_entercondition(data: bytes) -> list[dict]:
    """One record per level of each group, with its conditions. Raises ValueError unless they fill the file."""
    table_start = checked_string_table_start(data, FILE_NAME)
    reader = RecordReader(data, _FIRST_FIELD, table_start, FILE_NAME)
    strings = read_string_table(data)
    conditions = [_condition(reader, strings) for _ in range(_u32(reader))]
    by_key = {condition["key"]: condition for condition in conditions}
    records = [_level(reader, by_key) for _ in range(_u32(reader)) for _ in range(_u32(reader))]
    if not reader.at_end():
        raise ValueError(f"the levels end at 0x{reader.pos:X}, the string table starts at 0x{table_start:X}")
    return records
