"""`experience.bss`: character level rules per class type and level.

    PABR | class_group* | empty groups | string table | u32 string_table_start | u32 0
    class_group = u32 level_count | level_count x level record
    level record = class_type, level, require_exp, two EXP limits | stat body | attack and defense stats

There is no group count: the groups end at the first `level_count` of 0 or at
the string table. From client 2243 on, 50 groups with a `level_count` of 0
(class types 51 to 100) come before the string table. The
layouts differ in the size of the record head, in the stat body
(`_common/stat_body.py`), in what follows it and in the empty groups. Nothing in
the file names its layout, so it is read with the first layout, in client
order, whose records hold their own class and level. The 236-byte records of
Layouts 10 and 7 are told apart by `max_mp`, which is 1 on every record. Full
layouts in docs/file-formats/bss/experience_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import checked_string_table_start
from _common.record_reader import RecordReader
from _common.stat_body import (
    STAT_BODY_814,
    STAT_BODY_1036,
    STAT_BODY_1064,
    STAT_BODY_2919,
    STAT_BODY_3030,
    STAT_BODY_3326,
    STAT_BODY_3561,
    StatBody,
)


FILE_NAME = "experience.bss"
_FIRST_GROUP = 0x04
_COUNT = struct.Struct("<I")
# class_type, level, require_exp, then EXP limits that are 0 on every record.
_OLD_HEAD = struct.Struct("<B3xiq16x")
_MIDDLE_HEAD = struct.Struct("<Iiq16x")
_HEAD = struct.Struct("<Iiq24x")
# What follows the stat body holds the same values on every record: attacks and
# defenses, then up to client 2907 the damage rate and 11 dice string indexes,
# then on clients 1519 to 2891 three penetration values.
ATTACK_SIZE = 72
_DAMAGE_RATE_AND_DICE_SIZE = 48
_PENETRATION_SIZE = 12
_OLD_TAIL = ATTACK_SIZE + _DAMAGE_RATE_AND_DICE_SIZE
_LONG_TAIL = _OLD_TAIL + _PENETRATION_SIZE
# The groups of class types 51 to 100, empty from client 2243 on.
_EMPTY_GROUPS = 50
# `max_mp` of every level record.
_MAX_MP = 1


@dataclass(frozen=True)
class ExperienceLayout:
    """One documented level record shape. `number` is its Layout N in the doc."""

    number: int
    head: struct.Struct
    body: StatBody
    # Bytes after the stat body.
    tail_size: int
    # Groups with a level count of 0 between the last filled group and the string table.
    empty_groups: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    # Another layout has records of this size, so `max_mp` is checked.
    shares_record_size: bool = False

    @property
    def record_size(self) -> int:
        return self.head.size + self.body.format.size + self.tail_size

    @property
    def empty_groups_size(self) -> int:
        return self.empty_groups * _COUNT.size


# Newest first.
LAYOUTS = (
    ExperienceLayout(11, _HEAD, STAT_BODY_3561, ATTACK_SIZE, _EMPTY_GROUPS, (ClientRange(3561),)),
    ExperienceLayout(
        10, _HEAD, STAT_BODY_3326, ATTACK_SIZE, _EMPTY_GROUPS, (ClientRange(3464, 3537),), shares_record_size=True
    ),
    ExperienceLayout(9, _MIDDLE_HEAD, STAT_BODY_3326, ATTACK_SIZE, _EMPTY_GROUPS, (ClientRange(3326, 3458),)),
    ExperienceLayout(8, _MIDDLE_HEAD, STAT_BODY_3030, ATTACK_SIZE, _EMPTY_GROUPS, (ClientRange(3030, 3321),)),
    ExperienceLayout(
        7, _MIDDLE_HEAD, STAT_BODY_2919, ATTACK_SIZE, _EMPTY_GROUPS, (ClientRange(2919, 3021),), shares_record_size=True
    ),
    ExperienceLayout(6, _OLD_HEAD, STAT_BODY_1064, _OLD_TAIL, _EMPTY_GROUPS, (ClientRange(2900, 2907),)),
    ExperienceLayout(5, _OLD_HEAD, STAT_BODY_1064, _LONG_TAIL, _EMPTY_GROUPS, (ClientRange(2243, 2891),)),
    ExperienceLayout(4, _OLD_HEAD, STAT_BODY_1064, _LONG_TAIL, 0, (ClientRange(1519, 2235),)),
    ExperienceLayout(3, _OLD_HEAD, STAT_BODY_1064, _OLD_TAIL, 0, (ClientRange(1064, 1509),)),
    ExperienceLayout(2, _OLD_HEAD, STAT_BODY_1036, _OLD_TAIL, 0, (ClientRange(1036, 1058),)),
    ExperienceLayout(1, _OLD_HEAD, STAT_BODY_814, _OLD_TAIL, 0, (ClientRange(814, 1026),)),
)


def _read_record(reader: RecordReader, layout: ExperienceLayout) -> dict:
    class_type, level, require_exp = reader.unpack(layout.head)
    stats = layout.body.read(reader)
    if layout.shares_record_size and stats["max_mp"] != _MAX_MP:
        raise ValueError(f"{FILE_NAME} class {class_type} level {level} holds {stats['max_mp']} max_mp")
    reader.skip(layout.tail_size)
    return {
        "class_type": class_type,
        "level": level,
        "require_exp": require_exp,
        **stats,
    }


def _read_group(reader: RecordReader, layout: ExperienceLayout, level_count: int, index: int) -> list[dict]:
    """The level records of group `index`, level 0 first.

    Raises ValueError when a record holds another class than the group's
    first record or another level than its place, which means the record size
    or the group layout has changed.
    """
    records = [_read_record(reader, layout) for _ in range(level_count)]
    class_type = records[0]["class_type"]
    for level, record in enumerate(records):
        if (record["class_type"], record["level"]) != (class_type, level):
            raise ValueError(
                f"{FILE_NAME} group {index} record {level} holds class "
                f"{record['class_type']} level {record['level']}"
            )
    return records


def _read_groups(data: bytes, table_start: int, layout: ExperienceLayout) -> tuple[list[dict], int]:
    """Every level record of the groups, and where the groups end.

    Raises ValueError when class types do not rise from group to group.
    """
    reader = RecordReader(data, _FIRST_GROUP, table_start, FILE_NAME)
    records: list[dict] = []
    index = 0
    while not reader.at_end():
        (level_count,) = reader.unpack(_COUNT)
        if level_count == 0:
            return records, reader.pos - _COUNT.size
        group = _read_group(reader, layout, level_count, index)
        index += 1
        if records and group[0]["class_type"] <= records[-1]["class_type"]:
            raise ValueError(
                f"{FILE_NAME} class {group[0]['class_type']} follows class {records[-1]['class_type']}"
            )
        records.extend(group)
    return records, reader.pos


def _parse(data: bytes, layout: ExperienceLayout) -> list[dict]:
    table_start = checked_string_table_start(data, FILE_NAME)
    records, groups_end = _read_groups(data, table_start, layout)
    empty_size = table_start - groups_end
    if empty_size != layout.empty_groups_size:
        raise ValueError(f"{FILE_NAME} groups end {empty_size} bytes before its string table")
    if any(data[groups_end:table_start]):
        raise ValueError(f"{FILE_NAME} has data in the {empty_size} bytes before its string table")
    return records


def parse_experience_records(data: bytes) -> list[dict]:
    """Every level record in file order, the lowest class type first, read
    with the first layout (in client order) that fits.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse(data, layout))
