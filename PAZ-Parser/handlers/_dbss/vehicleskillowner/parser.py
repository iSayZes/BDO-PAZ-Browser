"""`vehicleskillowner.dbss`: the vehicle skills each servant can learn.

    u32 count | count x Record, back to back up to EOF
    Record: u32 character_id | u32 character_id_dup | u32 cant_learnable_rate
            | u32 skill_count | skill_count x 16-byte Skill

Each skill is a `vehicleskill.dbss` key with its learn weight (`able`), EXP
value and learn flag. That is Layout 3 (client 3561 on). Layout 2 (clients
2474 to 3537) stores the two character IDs as u16. Layout 1 (clients 1346 to
2468) also has no `cant_learnable_rate` (None in its records) and stores
`skill_key` as a u8, so a skill is 13 bytes. Nothing in the file names its
layout, so it is read with the first layout, in client order, that reads it
to the last byte. Full layout in docs/file-formats/dbss/vehicleskillowner_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.record_reader import RecordReader


FILE_NAME = "vehicleskillowner.dbss"

_COUNT = struct.Struct("<I")
_U32 = struct.Struct("<I")
_SKILL_FIELDS = ("skill_key", "able", "add_exp", "is_learn", "unknown_0d", "unknown_0e")


@dataclass(frozen=True)
class OwnerLayout:
    """One documented Record shape. `number` is its Layout N in the doc."""

    number: int
    # character_id | character_id_dup
    keys: struct.Struct
    # The record stores cant_learnable_rate before skill_count.
    has_cant_learnable_rate: bool
    # skill_key | able | add_exp | is_learn | unknown_0d | unknown_0e
    skill: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2474 added cant_learnable_rate and widened skill_key to
# a u32, client 3561 widened the character IDs.
LAYOUTS = (
    OwnerLayout(3, struct.Struct("<II"), True, struct.Struct("<IIIBBH"), (ClientRange(3561),)),
    OwnerLayout(2, struct.Struct("<HH"), True, struct.Struct("<IIIBBH"), (ClientRange(2474, 3537),)),
    OwnerLayout(1, struct.Struct("<HH"), False, struct.Struct("<BIIBBH"), (ClientRange(1346, 2468),)),
)
assert [layout.skill.size for layout in LAYOUTS] == [16, 16, 13]


def _parse_record(reader: RecordReader, layout: OwnerLayout, index: int) -> dict:
    character_id, character_id_dup = reader.unpack(layout.keys)
    if character_id_dup != character_id:
        raise ValueError(
            f"{FILE_NAME} record {index} at 0x{reader.pos - layout.keys.size:X} repeats "
            f"character {character_id_dup}, expected {character_id}"
        )
    cant_learnable_rate = reader.unpack(_U32)[0] if layout.has_cant_learnable_rate else None
    (skill_count,) = reader.unpack(_U32)
    if skill_count * layout.skill.size > reader.remaining():
        raise ValueError(f"{FILE_NAME} record {index}: {skill_count:,} skills run past the file")
    return {
        "character_id": character_id,
        "cant_learnable_rate": cant_learnable_rate,
        "skills": [dict(zip(_SKILL_FIELDS, reader.unpack(layout.skill), strict=True)) for _ in range(skill_count)],
    }


def _parse_layout(data: bytes, layout: OwnerLayout) -> list[dict]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    (count,) = reader.unpack(_COUNT)
    records = [_parse_record(reader, layout, index) for index in range(count)]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME}: {reader.remaining():,} bytes follow record {count}")
    return records


def parse_vehicleskillowner_records(data: bytes) -> list[dict]:
    """Every servant in file order, each with its `skills` list, read with
    the first layout (in client order) that reads the file to its last byte.

    Raises ValueError, naming where each layout broke, when none fits: a
    record runs past the file, a record's `character_id_dup` differs from its
    `character_id`, or bytes follow the last declared record.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_layout(data, layout))
