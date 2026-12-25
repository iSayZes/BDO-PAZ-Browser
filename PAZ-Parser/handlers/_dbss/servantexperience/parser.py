"""`servantexperience.dbss`: one record per servant (mount or ship) and level.

`servantexperienceoffset.dbss` keys each record by its character ID and level
and points at its first byte. A record is a fixed head with the
`experience.bss` stat body, three inline `1D1` strings, six level-up dice
strings and a zero tail. Layout 3 (client 3561 on) is the live record, with
u32 character IDs, a u32 level in the index and 16 more zero bytes around
`max_varied_speed`. Layout 2 (clients 3326 to 3537) has u16 character IDs and
a u16 level in the index. Layout 1 (clients 1338 to 2907) adds an i16 after
`max_mp` and a u32 before the dice, and moves the zero gaps, so a record is 14
bytes longer than in Layout 2.
Nothing in the file names its layout, so it is read with the first layout, in
client order, whose records all end at their index size. Layouts in
docs/file-formats/dbss/servantexperience_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import whole_float
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import COUNT_SIZE, counted_row_values
from _common.record_reader import RecordReader


FILE_NAME = "servantexperience.dbss"
OFFSET_FILE = "servantexperienceoffset.dbss"

_U32 = struct.Struct("<I")
_I16 = struct.Struct("<h")
_BODY_STRING_COUNT = 3
_MIDDLE_RESERVED_SIZE = 48
_DICE_COUNT = 6
_TAIL_RESERVED_SIZE = 32
_MOVE_STAT_COUNT = 4
_HP_DICE_SLOT = 0
_STAMINA_DICE_SLOT = 1
_MOVE_DICE_SLOTS = slice(2, 6)


@dataclass(frozen=True)
class LevelLayout:
    """One documented Level Record shape. `number` is its Layout N in the doc."""

    number: int
    # character_id, level (i32, as the 2016 _level), exp, max_hp, max_mp.
    head: struct.Struct
    # One row of the offset file: character_id, level, offset, size.
    index_row: struct.Struct
    # The index key as one number is `level << level_shift | character_id`.
    level_shift: int
    # From after max_mp (Layout 1: after unknown_old_16) to the end of stats:
    # unknown_2a, the four max lucks, max_weight, unknown_5a,
    # max_varied_speed[3], unknown_7a, stats[8]. Every skipped byte is 0.
    stat_body: struct.Struct
    # Layout 1: the i16 unknown_old_16 after max_mp and the u32
    # unknown_old_11a between unknown_e0 and growth_dice.
    has_old_fields: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    LevelLayout(
        3,
        head=struct.Struct("<IiQfI"),
        index_row=struct.Struct("<4I"),
        level_shift=32,
        stat_body=struct.Struct("<20xf20x4Iqf24x3I8xf12x8I"),
        has_old_fields=False,
        clients=(ClientRange(3561),),
    ),
    LevelLayout(
        2,
        head=struct.Struct("<HiQfI"),
        index_row=struct.Struct("<HHII"),
        level_shift=16,
        stat_body=struct.Struct("<20xf20x4Iqf16x3If12x8I"),
        has_old_fields=False,
        clients=(ClientRange(3326, 3537),),
    ),
    LevelLayout(
        1,
        head=struct.Struct("<HiQfI"),
        index_row=struct.Struct("<HHII"),
        level_shift=16,
        stat_body=struct.Struct("<20xf20x4Iqf28x3If8x8I"),
        has_old_fields=True,
        clients=(ClientRange(1338, 2907),),
    ),
)


def parse_servantexperience_offset_records(data: bytes) -> list[dict]:
    """One dict per `servantexperienceoffset.dbss` row, in file order.

    Raises ValueError when the rows of no layout fill the file.
    """
    return parse_with_layouts(LAYOUTS, OFFSET_FILE, lambda layout: _offset_records(data, layout))


def _offset_records(data: bytes, layout: LevelLayout) -> list[dict]:
    return [
        {
            "servant_key": level << layout.level_shift | character_id,
            "character_id": character_id,
            "level": level,
            "offset": offset,
            "size": size,
        }
        for character_id, level, offset, size in counted_row_values(data, layout.index_row, OFFSET_FILE)
    ]


def parse_servantexperience_records(data: bytes, offset_data: bytes) -> list[dict]:
    """Every level record, in file order, read with the first layout (in
    client order) that reads every record to exactly its size.

    Raises ValueError when the counts disagree, and, naming where each layout
    broke, when no layout fits: a record runs past its size or the file, or
    its first bytes do not repeat its offset row's servant and level.
    """
    if data[:COUNT_SIZE] != offset_data[:COUNT_SIZE]:
        raise ValueError(f"{FILE_NAME} count does not match the row count of {OFFSET_FILE}")
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_records(data, offset_data, layout))


def _parse_records(data: bytes, offset_data: bytes, layout: LevelLayout) -> list[dict]:
    rows = sorted(_offset_records(offset_data, layout), key=lambda row: row["offset"])
    return [_parse_record(data, row, layout) for row in rows]


def _parse_record(data: bytes, row: dict, layout: LevelLayout) -> dict:
    character_id, level = row["character_id"], row["level"]
    label = f"servant {character_id} level {level}"
    reader = RecordReader(data, row["offset"], row["offset"] + row["size"], label)
    head_id, head_level, exp, max_hp, max_mp = reader.unpack(layout.head)
    if (head_id, head_level) != (character_id, level):
        raise ValueError(f"{label} record starts with servant {head_id} level {head_level}")

    old_fields: dict[str, int] = {}
    if layout.has_old_fields:
        old_fields["unknown_old_16"] = reader.unpack(_I16)[0]
    stat_fields = _stat_fields(reader.unpack(layout.stat_body))
    body_strings, body_values = _read_body_strings(reader)
    reader.skip(_MIDDLE_RESERVED_SIZE)
    if layout.has_old_fields:
        old_fields["unknown_old_11a"] = reader.unpack(_U32)[0]
    growth_dice = [reader.text(wide=True) for _ in range(_DICE_COUNT)]
    reader.skip(_TAIL_RESERVED_SIZE)
    if not reader.at_end():
        raise ValueError(f"{label} has {reader.remaining()} bytes after its tail")

    return {
        "servant_key": row["servant_key"],
        "character_id": character_id,
        "level": level,
        "exp": exp,
        "max_hp": whole_float(max_hp),
        "max_mp": max_mp,
        **stat_fields,
        "growth_dice": growth_dice,
        "unknown_aa": body_strings,
        "unknown_aa_values": body_values,
        **old_fields,
    }


def _stat_fields(values: tuple) -> dict:
    """The record fields of one unpacked `LevelLayout.stat_body`."""
    (
        unknown_2a,
        max_critical_rate, max_drop_item_luck, max_fishing_luck, max_collection_luck,
        max_weight, unknown_5a,
        varied_speed_0, varied_speed_1, varied_speed_2, unknown_7a,
        *stats,
    ) = values
    return {
        "max_weight": max_weight,
        "acceleration": stats[0],
        "speed": stats[1],
        "turn": stats[2],
        "brake": stats[3],
        "cannon_stats": stats[_MOVE_STAT_COUNT:],
        "max_critical_rate": max_critical_rate,
        "max_drop_item_luck": max_drop_item_luck,
        "max_fishing_luck": max_fishing_luck,
        "max_collection_luck": max_collection_luck,
        "max_varied_speed": [varied_speed_0, varied_speed_1, varied_speed_2],
        "unknown_2a": whole_float(unknown_2a),
        "unknown_5a": whole_float(unknown_5a),
        "unknown_7a": whole_float(unknown_7a),
    }


def _read_body_strings(reader: RecordReader) -> tuple[list[str], list[int]]:
    """The three `1D1` Body Strings: their texts and the u32 after each."""
    strings: list[str] = []
    values: list[int] = []
    for _ in range(_BODY_STRING_COUNT):
        strings.append(reader.text(wide=True))
        values.append(reader.unpack(_U32)[0])
    return strings, values


def hp_dice(growth_dice: list[str]) -> str:
    return growth_dice[_HP_DICE_SLOT]


def stamina_dice(growth_dice: list[str]) -> str:
    return growth_dice[_STAMINA_DICE_SLOT]


def move_dice(growth_dice: list[str]) -> str:
    """The movement die, or the four joined when they differ."""
    dice = growth_dice[_MOVE_DICE_SLOTS]
    return dice[0] if len(set(dice)) == 1 else ", ".join(dice)
