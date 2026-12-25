"""`experience.bss`: character level rules per class type and level.

    PABR | class_group* | zero run | string table | u32 string_table_start | u32 0
    class_group = u32 level_count | level_count x level record

There is no group count: the groups end at the first `level_count` of 0 or at
the string table, and the bytes left before the string table are 0. Layout 3
(client 3561 on) has 252-byte level records and a 200-byte zero run. Layout 2
(clients 2919 to 3537) has 236-byte records, whose stat body is 16 bytes shorter,
and the same zero run. Layout 1
(clients 1519 to 2891) has 298-byte records with a u8 class type and a
270-byte stat body, and a zero run of 0 bytes (up to client 2235) or 200 bytes
(from client 2243). Nothing in the file names its layout, so it is read with
the first layout, in client order, whose records hold their own class and
level. Full layouts in docs/file-formats/bss/experience_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import checked_string_table_start
from _common.record_reader import RecordReader
from .stat_body import LAYOUT_1_STAT_BODY, LAYOUT_2_STAT_BODY, STAT_BODY, stat_fields


FILE_NAME = "experience.bss"
_FIRST_GROUP = 0x04
_COUNT = struct.Struct("<I")
# u32 class_type, u32 level, u64 require_exp and 20 zero bytes.
_HEAD = struct.Struct("<IIQ20x")


@dataclass(frozen=True)
class ExperienceLayout:
    """One documented level record shape. `number` is its Layout N in the doc."""

    number: int
    # class_type, level and require_exp, then the zero bytes before the stat body.
    head: struct.Struct
    body: struct.Struct
    # The sizes the zero run between the last group and the string table takes.
    zero_runs: tuple[int, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    ExperienceLayout(3, _HEAD, STAT_BODY, (200,), (ClientRange(3561),)),
    ExperienceLayout(2, _HEAD, LAYOUT_2_STAT_BODY, (200,), (ClientRange(2919, 3021), ClientRange(3464, 3537))),
    # u8 class_type, 3 bytes (byte 1 differs from build to build, see the doc),
    # u32 level, u64 require_exp (0 on client 1784) and 12 zero bytes.
    ExperienceLayout(
        1, struct.Struct("<B3xIQ12x"), LAYOUT_1_STAT_BODY, (0, 200), (ClientRange(1519, 2891),)
    ),
)


def _read_record(reader: RecordReader, layout: ExperienceLayout) -> dict:
    class_type, level, require_exp = reader.unpack(layout.head)
    return {
        "class_type": class_type,
        "level": level,
        "require_exp": require_exp,
        **stat_fields(reader.unpack(layout.body)),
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
    zero_run = table_start - groups_end
    if zero_run not in layout.zero_runs:
        raise ValueError(f"{FILE_NAME} groups end {zero_run} bytes before its string table")
    if any(data[groups_end:table_start]):
        raise ValueError(f"{FILE_NAME} has data in the {zero_run} bytes before its string table")
    return records


def parse_experience_records(data: bytes) -> list[dict]:
    """Every level record in file order, the lowest class type first, read
    with the first layout (in client order) that fits.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse(data, layout))
