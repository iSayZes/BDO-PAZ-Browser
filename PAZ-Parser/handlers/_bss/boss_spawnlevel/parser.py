"""`boss_spawnlevel.bss`: the difficulty levels of the Guild Boss Summon window.

    PABR | u32 count | count x group | string table | u32 table_start | u32 0
    group: u32 entry_count | entry_count x 25-byte entry
    entry: u32 boss_key | u8 level | u32 skill_key | u32 reward_item_id
           | u32 image (string index) | u32 spawn_character_id | u32 character_id

`boss_key` is the key of `boss_spawn.bss`. That is Layout 4 (client 3561
on). The last two fields are u16 in Layout 3 (clients 3412 to 3537), a 21-byte
entry. A Layout 2 entry (clients 1280 to 3402) is 19 bytes and ends before
`character_id`, a Layout 1 entry (clients 1256 to 1276) is 17 bytes and ends
before `spawn_character_id`. A field a layout lacks is None. Nothing in the file names its layout,
so it is read with the first layout, in client order, whose groups end where
the string table starts. Layouts in
docs/file-formats/bss/boss_spawnlevel_bss.md.
"""

from __future__ import annotations

import struct
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import (
    HEADER_SIZE,
    check_rows_end,
    checked_string_table_start,
    read_string_table,
    string_at,
)
from _common.record_reader import RecordReader
from _common.ui_texture import ui_texture_path


FILE_NAME = "boss_spawnlevel.bss"

_COUNT = struct.Struct("<I")
_ENTRY_HEAD = struct.Struct("<IBIII")


@dataclass(frozen=True)
class EntryLayout:
    """One documented Entry shape. `number` is its Layout N in the doc."""

    number: int
    # spawn_character_id, then character_id, as far as the layout stores them.
    tail: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 1280 added spawn_character_id to the end of an entry, client 3412
# added character_id, client 3561 widened both fields.
LAYOUTS = (
    EntryLayout(4, struct.Struct("<II"), (ClientRange(3561),)),
    EntryLayout(3, struct.Struct("<HH"), (ClientRange(3412, 3537),)),
    EntryLayout(2, struct.Struct("<H"), (ClientRange(1280, 3402),)),
    EntryLayout(1, struct.Struct("<"), (ClientRange(1256, 1276),)),
)


def _read_entry(reader: RecordReader, strings: list[str], layout: EntryLayout) -> dict:
    boss_key, level, skill_key, reward_item_id, image = reader.unpack(_ENTRY_HEAD)
    characters = reader.unpack(layout.tail)
    spawn_character_id, character_id = (*characters, None, None)[:2]
    return {
        "boss_key": boss_key,
        "level": level,
        "character_id": character_id,
        "spawn_character_id": spawn_character_id,
        "skill_key": skill_key,
        "reward_item_id": reward_item_id,
        "image_path": ui_texture_path(string_at(strings, image)),
    }


def _read_groups(data: bytes, table_start: int, strings: list[str], layout: EntryLayout) -> list[dict]:
    reader = RecordReader(data, HEADER_SIZE, table_start, FILE_NAME)
    records: list[dict] = []
    for _ in range(u32(data, 4)):
        (entry_count,) = reader.unpack(_COUNT)
        records.extend(_read_entry(reader, strings, layout) for _ in range(entry_count))
    check_rows_end(data, reader.pos, f"{FILE_NAME} groups")
    return records


def parse_boss_spawnlevel_records(data: bytes) -> list[dict]:
    """Every entry of every group, in file order, read with the first layout
    (in client order) whose groups end where the string table starts.

    Raises ValueError on a bad magic, or, naming where each layout broke,
    when no layout fits.
    """
    table_start = checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_groups(data, table_start, strings, layout))


def boss_character(record: dict) -> int | None:
    """The boss of an entry: its `character_id`, else the character the summon
    spawns, which is all Layout 2 stores. None on Layout 1."""
    return record["spawn_character_id"] if record["character_id"] is None else record["character_id"]


def boss_characters(records: Iterable[dict]) -> dict[int, int]:
    """Boss key -> the boss character of its lowest level. Empty on Layout 1,
    which stores no character."""
    characters: dict[int, int] = {}
    for record in sorted(records, key=lambda r: r["level"]):
        character = boss_character(record)
        if character is not None:
            characters.setdefault(record["boss_key"], character)
    return characters


def boss_level_counts(records: Iterable[dict]) -> Counter[int]:
    """Boss key -> its number of difficulty levels."""
    return Counter(record["boss_key"] for record in records)


def optional_level_records(data: bytes | None) -> list[dict]:
    """The entries of an optional companion, empty when it is missing or
    unreadable, for tables that show the boss names only as a convenience."""
    if data is None:
        return []
    try:
        return parse_boss_spawnlevel_records(data)
    except ValueError:
        return []


def optional_boss_characters(data: bytes | None) -> dict[int, int]:
    """`boss_characters` of an optional companion (`optional_level_records`)."""
    return boss_characters(optional_level_records(data))
