"""`familyworkoption.bss`: the works of the family work system and their places (client 3537 on).

    Options | u32 count, count x Work Type
            | per work type: u32 count, count x Place
            | u32 0 | u32 count, count x Category

A bare file, with no magic and no string table. Full layout in
docs/file-formats/bss/familyworkoption_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.record_reader import RecordReader


FILE_NAME = "familyworkoption.bss"

_U8 = struct.Struct("<B")
_U32 = struct.Struct("<I")
# The fields before the byte pair count, unknown_00 to unknown_17.
_OPTIONS_HEAD = struct.Struct("<IIHfIIBB")
_BYTE_PAIR = struct.Struct("<BB")
# Seven u32, six u16 pairs and a u32 after the byte pairs.
_OPTIONS_TAIL = struct.Struct("<7I12HI")
_WORK_TYPE_TAIL = struct.Struct("<II")
_PLACE_HEAD = struct.Struct("<BHBI")
_PLACE_KNOWLEDGE = struct.Struct("<IB")
_POSITION = struct.Struct("<fffI")
_PLACE_TAIL = struct.Struct("<II")


@dataclass(frozen=True)
class FamilyWorkOption:
    """`options` are the values before the works, in file order; no meaning is known for them."""

    options: list[float]
    work_types: list[dict]
    places: list[dict]
    categories: list[dict]


def _u32(reader: RecordReader) -> int:
    return reader.unpack(_U32)[0]


def _options(reader: RecordReader) -> list[float]:
    head = reader.unpack(_OPTIONS_HEAD)
    pairs = [value for _ in range(_u32(reader)) for value in reader.unpack(_BYTE_PAIR)]
    return [*head, *pairs, *reader.unpack(_OPTIONS_TAIL)]


def _work_type(reader: RecordReader) -> dict:
    (work_type,) = reader.unpack(_U8)
    name_kr = reader.text(wide=True)
    unknown_00, unknown_04 = reader.unpack(_WORK_TYPE_TAIL)
    return {
        "work_type": work_type,
        "work_type_name_kr": name_kr,
        "unknown_work_type_name_kr_00": unknown_00,
        "unknown_work_type_name_kr_04": unknown_04,
    }


def _place(reader: RecordReader) -> dict:
    work_type, place_index, unknown_03, storage_node_key = reader.unpack(_PLACE_HEAD)
    name_kr = reader.text(wide=True)
    knowledge_id, unknown_04 = reader.unpack(_PLACE_KNOWLEDGE)
    positions = [reader.unpack(_POSITION) for _ in range(_u32(reader))]
    unknown_positions_00, unknown_positions_04 = reader.unpack(_PLACE_TAIL)
    return {
        "work_type": work_type,
        "place_index": place_index,
        "unknown_03": unknown_03,
        "storage_node_key": storage_node_key,
        "place_name_kr": name_kr,
        "knowledge_id": knowledge_id,
        "unknown_place_name_kr_04": unknown_04,
        "positions": [[x, y, z] for x, y, z, _ in positions],
        "unknown_positions_00": unknown_positions_00,
        "unknown_positions_04": unknown_positions_04,
    }


def _category(reader: RecordReader) -> dict:
    (category,) = reader.unpack(_U8)
    name_kr = reader.text(wide=True)
    return {
        "category": category,
        "category_name_kr": name_kr,
        "work_types": [reader.unpack(_U8)[0] for _ in range(_u32(reader))],
    }


def parse_familyworkoption(data: bytes) -> FamilyWorkOption:
    """The works, their places and the categories. Raises ValueError unless they fill the file."""
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    options = _options(reader)
    work_types = [_work_type(reader) for _ in range(_u32(reader))]
    places = [_place(reader) for _ in work_types for _ in range(_u32(reader))]
    zero = _u32(reader)
    if zero:
        raise ValueError(f"{zero:,} instead of 0 after the last place at 0x{reader.pos - _U32.size:X}")
    categories = [_category(reader) for _ in range(_u32(reader))]
    if not reader.at_end():
        raise ValueError(f"{reader.remaining()} bytes left after the last category at 0x{reader.pos:X}")
    return FamilyWorkOption(options, work_types, places, categories)
