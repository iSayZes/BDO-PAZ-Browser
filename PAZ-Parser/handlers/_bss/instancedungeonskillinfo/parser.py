"""`instancedungeonskillinfo.bss`: the skills per class type and quick slot, then a table keyed by skill.

    PABR | 2 x Slot Table | u32 skill_entry_count | skill_entry_count x Skill Entry
    | string table | u32 table_start | u32 0
    Slot Table: class_row_count x Class Row
    Class Row: 10 x (u64 skill_key_count | skill_key_count x u32 skill_key)
    Skill Entry: u16 skill_no | u16 skill_level | u32 quick_view_icon_count
        | quick_view_icon_count x u8 quick_view_icon

The first table holds the skills everyone learns and the default skills, the
second the extra mastery skills. The file stores no class row count: 97 in
Layout 5 (client 3381 on, the row count of `skillquickslotinfo.bss` too), 87 in
Layout 4 (clients 2250 to 3373) and 82 before. Layout 2 (clients 1250 to 1594)
and Layout 1 (clients 1173 to 1246) have only the first table. Layout 1 also
has a list of descriptions after the entries, which later clients keep in
`instancedungeonskillstatic.dbss`:

    u32 description_count | description_count x
    (u16 skill_no | u16 skill_level | u32 description_kr_ref)

82 rows are the class types 0 to 100 without 32 to 50. The lists of clients
from 2243 on are empty, so the class types of their added rows are not known.

The file is read with the first layout, in client order, whose entries end
where the string table starts. A `skillquickslotinfo.bss` with a row count no
layout has gives Layout 5 its count, so a patch that adds class rows still reads. Layouts in
docs/file-formats/bss/instancedungeonskillinfo_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Mapping
from dataclasses import dataclass, field, replace

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import check_rows_end, checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "instancedungeonskillinfo.bss"
SLOT_COUNT = 10
# Rows 0 to 31 are their own class type, rows 32 to 81 the class types 51 to 100.
_CLASS_TYPES_82 = (*range(32), *range(51, 101))

_U32 = struct.Struct("<I")
_U64 = struct.Struct("<Q")
_ENTRY_HEAD = struct.Struct("<HHI")
# skill_no, skill_level, description_kr_ref
_DESCRIPTION = struct.Struct("<HHI")
# Right after the PABR magic: the file has no row count.
_ROWS_AT = 4


@dataclass(frozen=True)
class ClassRowLayout:
    """One documented set of Slot Tables. `number` is its Layout N in the doc."""

    number: int
    # The class type of each row of a Slot Table.
    class_types: tuple[int, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    slot_table_count: int = 2
    has_descriptions: bool = False


# Newest first. The count grows with the class types of the client.
LAYOUTS = (
    ClassRowLayout(5, tuple(range(97)), (ClientRange(3381),)),
    ClassRowLayout(4, tuple(range(87)), (ClientRange(2250, 3373),)),
    ClassRowLayout(3, _CLASS_TYPES_82, (ClientRange(1598, 2243),)),
    ClassRowLayout(2, _CLASS_TYPES_82, (ClientRange(1250, 1594),), slot_table_count=1),
    ClassRowLayout(1, _CLASS_TYPES_82, (ClientRange(1173, 1246),), slot_table_count=1, has_descriptions=True),
)


@dataclass(frozen=True)
class SkillList:
    slot_table: int
    class_type: int
    slot: int
    skill_keys: tuple[int, ...]


@dataclass(frozen=True)
class SkillEntry:
    skill_no: int
    skill_level: int
    quick_view_icons: tuple[int, ...]


@dataclass(frozen=True)
class InstanceDungeonSkills:
    # The lists that hold keys, in file order.
    lists: tuple[SkillList, ...]
    entries: tuple[SkillEntry, ...]
    # Korean quick slot description by skill number, in Layout 1 only.
    descriptions_kr: Mapping[int, str] = field(default_factory=dict)


def _read_keys(reader: RecordReader, what: str) -> tuple[int, ...]:
    (count,) = reader.unpack(_U64)
    if count * _U32.size > reader.remaining():
        raise ValueError(f"{what} count {count:,} at 0x{reader.pos - _U64.size:X} runs past the rows")
    return tuple(reader.unpack(struct.Struct(f"<{count}I")))


def _read_entry(reader: RecordReader) -> SkillEntry:
    skill_no, skill_level, value_count = reader.unpack(_ENTRY_HEAD)
    if value_count > reader.remaining():
        raise ValueError(f"{FILE_NAME} skill {skill_no} value count {value_count:,} runs past the rows")
    return SkillEntry(skill_no, skill_level, tuple(reader.unpack(struct.Struct(f"<{value_count}B"))))


def _read_descriptions(data: bytes, reader: RecordReader) -> dict[int, str]:
    (count,) = reader.unpack(_U32)
    if count * _DESCRIPTION.size > reader.remaining():
        raise ValueError(f"{FILE_NAME} description count {count:,} runs past the rows")
    strings = read_string_table(data)
    rows = [reader.unpack(_DESCRIPTION) for _ in range(count)]
    return {skill_no: string_at(strings, ref) for skill_no, _skill_level, ref in rows}


def _parse(data: bytes, rows_end: int, layout: ClassRowLayout) -> InstanceDungeonSkills:
    reader = RecordReader(data, _ROWS_AT, rows_end, FILE_NAME)
    lists: list[SkillList] = []
    addresses = (
        (slot_table, class_type, slot)
        for slot_table in range(layout.slot_table_count)
        for class_type in layout.class_types
        for slot in range(SLOT_COUNT)
    )
    for slot_table, class_type, slot in addresses:
        keys = _read_keys(reader, f"{FILE_NAME} table {slot_table} class {class_type} slot {slot}")
        if keys:
            lists.append(SkillList(slot_table, class_type, slot, keys))
    (entry_count,) = reader.unpack(_U32)
    entries = tuple(_read_entry(reader) for _ in range(entry_count))
    descriptions_kr = _read_descriptions(data, reader) if layout.has_descriptions else {}
    check_rows_end(data, reader.pos, f"{FILE_NAME} skill entries")
    return InstanceDungeonSkills(tuple(lists), entries, descriptions_kr)


def _layouts_for(class_row_count: int | None) -> tuple[ClassRowLayout, ...]:
    """`LAYOUTS`, the newest one with `class_row_count` rows when no layout has that many."""
    if class_row_count is None or any(len(layout.class_types) == class_row_count for layout in LAYOUTS):
        return LAYOUTS
    return (replace(LAYOUTS[0], class_types=tuple(range(class_row_count))), *LAYOUTS[1:])


def parse_instancedungeonskillinfo(data: bytes, class_row_count: int | None = None) -> InstanceDungeonSkills:
    """The filled skill lists and the skill entries, in file order, read with
    the first layout (in client order) whose entries end at the string table.
    `class_row_count` is that of the client's `skillquickslotinfo.bss`, when known.

    Raises ValueError on a bad magic, or, naming where each layout broke,
    when no layout fits.
    """
    rows_end = checked_string_table_start(data, FILE_NAME)
    return parse_with_layouts(_layouts_for(class_row_count), FILE_NAME, lambda layout: _parse(data, rows_end, layout))
