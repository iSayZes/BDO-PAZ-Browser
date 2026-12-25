"""`boss_spawnlevel.bss`: the difficulty levels of the Guild Boss Summon window.

    PABR | u32 count | count x group | string table | u32 table_start | u32 0
    group: u32 entry_count | entry_count x 25-byte entry
    entry: u32 boss_key | u8 level | u16 | u16 | u32 reward_item_id
           | u32 image (string index) | u32 | u32 character_id

`boss_key` is the key of `boss_spawn.bss`. That is Layout 3 (client 3561
on). The last two fields are u16 in Layout 2 (clients 3412 to 3537), a 21-byte
entry. A Layout 1 entry (clients 1280 to 3402) is 19 bytes and ends before
`character_id`, which is None there. Nothing in the file names its layout,
so it is read with the first layout, in client order, whose groups end where
the string table starts. Layouts in
docs/file-formats/bss/boss_spawnlevel_bss.md.
"""

from __future__ import annotations

import struct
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
_ENTRY_HEAD = struct.Struct("<IBHHII")


@dataclass(frozen=True)
class EntryLayout:
    """One documented Entry shape. `number` is its Layout N in the doc."""

    number: int
    # unknown_11, then character_id.
    tail: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3412 added character_id to the end of an entry, client 3561 widened both fields.
LAYOUTS = (
    EntryLayout(3, struct.Struct("<II"), (ClientRange(3561),)),
    EntryLayout(2, struct.Struct("<HH"), (ClientRange(3412, 3537),)),
    EntryLayout(1, struct.Struct("<H"), (ClientRange(1280, 3402),)),
)


def _read_entry(reader: RecordReader, strings: list[str], layout: EntryLayout) -> dict:
    boss_key, level, unknown_05, unknown_07, reward_item_id, image = reader.unpack(_ENTRY_HEAD)
    unknown_11, *characters = reader.unpack(layout.tail)
    return {
        "boss_key": boss_key,
        "level": level,
        "character_id": characters[0] if characters else None,
        "reward_item_id": reward_item_id,
        "image_path": ui_texture_path(string_at(strings, image)),
        "unknown_05": unknown_05,
        "unknown_07": unknown_07,
        "unknown_11": unknown_11,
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


def boss_characters(data: bytes) -> dict[int, int]:
    """Boss key -> the boss character of its lowest level. Empty on Layout 1,
    which stores no character.

    Raises ValueError as `parse_boss_spawnlevel_records` does.
    """
    characters: dict[int, int] = {}
    for record in sorted(parse_boss_spawnlevel_records(data), key=lambda r: r["level"]):
        if record["character_id"] is not None:
            characters.setdefault(record["boss_key"], record["character_id"])
    return characters


def optional_boss_characters(data: bytes | None) -> dict[int, int]:
    """`boss_characters` of an optional companion; empty when it is missing or
    unreadable, for tables that show the boss names only as a convenience."""
    if data is None:
        return {}
    try:
        return boss_characters(data)
    except ValueError:
        return {}
