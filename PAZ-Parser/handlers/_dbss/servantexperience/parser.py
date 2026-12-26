"""`servantexperience.dbss`: one record per servant (mount or ship) and level.

`servantexperienceoffset.dbss` keys each record by its character ID and level
and points at its first byte. A record is a fixed head, the stat body of
`experience.bss` (`_common/stat_body.py`), the servant stats, three attacks
and defenses and ten level-up dice strings. Layout 6 (client 3561 on) is the
live record, with u32 character IDs and a u32 level in the index. Layouts 5
to 2 have u16 ones and differ in the stat body. Layout 2 (clients 1338 to
2907) also has a damage rate before the dice. Layout 1 (clients 1256 to 1335)
is Layout 2 with four servant stats and six dice.
Nothing in the file names its layout, so it is read with the first layout, in
client order, whose records all end at their index size. Layouts in
docs/file-formats/dbss/servantexperience_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import COUNT_SIZE, counted_row_values
from _common.record_reader import RecordReader
from _common.stat_body import (
    STAT_BODY_1064,
    STAT_BODY_2919,
    STAT_BODY_3030,
    STAT_BODY_3326,
    STAT_BODY_3561,
    StatBody,
)


FILE_NAME = "servantexperience.dbss"
OFFSET_FILE = "servantexperienceoffset.dbss"

_I32 = struct.Struct("<i")
_F32 = struct.Struct("<f")
_ATTACK_COUNT = 3
# Three defenses of four f32, 0 on every record.
_DEFENSES_SIZE = 48
# `CppEnums.ServantStatType` values, the first four are the movement stats.
_STAT_COUNT = 8
_MOVE_STAT_COUNT = 4
# HP and stamina, then one per servant stat.
_POOL_DICE_COUNT = 2
_HP_DICE_SLOT = 0
_STAMINA_DICE_SLOT = 1
_MOVE_DICE_SLOTS = slice(_POOL_DICE_COUNT, _POOL_DICE_COUNT + _MOVE_STAT_COUNT)

# character_id, level, exp.
_HEAD = struct.Struct("<HiQ")
_WIDE_HEAD = struct.Struct("<IiQ")
# One row of the offset file: character_id, level, offset, size.
_INDEX_ROW = struct.Struct("<HHII")
_WIDE_INDEX_ROW = struct.Struct("<4I")


@dataclass(frozen=True)
class LevelLayout:
    """One documented Level Record shape. `number` is its Layout N in the doc."""

    number: int
    body: StatBody
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    head: struct.Struct = _HEAD
    index_row: struct.Struct = _INDEX_ROW
    # The index key as one number is `level << level_shift | character_id`.
    level_shift: int = 16
    stat_count: int = _STAT_COUNT
    # An i32 between the defenses and growth_dice.
    has_damage_rate: bool = False


# Newest first.
LAYOUTS = (
    LevelLayout(
        6, STAT_BODY_3561, (ClientRange(3561),), head=_WIDE_HEAD, index_row=_WIDE_INDEX_ROW, level_shift=32
    ),
    LevelLayout(5, STAT_BODY_3326, (ClientRange(3326, 3537),)),
    LevelLayout(4, STAT_BODY_3030, (ClientRange(3030, 3321),)),
    LevelLayout(3, STAT_BODY_2919, (ClientRange(2919, 3021),)),
    LevelLayout(2, STAT_BODY_1064, (ClientRange(1338, 2907),), has_damage_rate=True),
    LevelLayout(1, STAT_BODY_1064, (ClientRange(1256, 1335),), stat_count=_MOVE_STAT_COUNT, has_damage_rate=True),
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
    head_id, head_level, exp = reader.unpack(layout.head)
    if (head_id, head_level) != (character_id, level):
        raise ValueError(f"{label} record starts with servant {head_id} level {head_level}")

    body = layout.body.read(reader)
    stats = [reader.unpack(_I32)[0] for _ in range(layout.stat_count)]
    attack_dice, accuracy = _read_attacks(reader)
    reader.skip(_DEFENSES_SIZE)
    damage_rate = reader.unpack(_I32)[0] if layout.has_damage_rate else None
    growth_dice = [reader.text(wide=True) for _ in range(_POOL_DICE_COUNT + layout.stat_count)]
    if not reader.at_end():
        raise ValueError(f"{label} has {reader.remaining()} bytes after its dice")

    return {
        "servant_key": row["servant_key"],
        "character_id": character_id,
        "level": level,
        "exp": exp,
        **body,
        "acceleration": stats[0],
        "speed": stats[1],
        "turn": stats[2],
        "brake": stats[3],
        "cannon_stats": stats[_MOVE_STAT_COUNT:],
        "attack_dice": attack_dice,
        "accuracy": accuracy,
        "damage_rate": damage_rate,
        "growth_dice": growth_dice,
    }


def _read_attacks(reader: RecordReader) -> tuple[list[str], list[float]]:
    """The damage dice and the accuracy of the direct, ranged and magic attack."""
    dice: list[str] = []
    accuracy: list[float] = []
    for _ in range(_ATTACK_COUNT):
        dice.append(reader.text(wide=True))
        accuracy.append(reader.unpack(_F32)[0])
    return dice, accuracy


def hp_dice(growth_dice: list[str]) -> str:
    return growth_dice[_HP_DICE_SLOT]


def stamina_dice(growth_dice: list[str]) -> str:
    return growth_dice[_STAMINA_DICE_SLOT]


def move_dice(growth_dice: list[str]) -> str:
    """The movement die, or the four joined when they differ."""
    dice = growth_dice[_MOVE_DICE_SLOTS]
    return dice[0] if len(set(dice)) == 1 else ", ".join(dice)
