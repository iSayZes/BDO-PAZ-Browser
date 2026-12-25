"""`itembuildkit.bss`: the structures each siege build kit item places.

    PABR | u32 kit_count | kit_count x Kit | String Table | u32 table_start | u32 0
    Kit: u32 entry_count | entry_count x Entry
    Entry: u32 item_key | u32 character_key | u32 use_condition
    | u32 contents_event_type | u32 contents_event_param1 | u32 icon_image_file
    | u32 description | u32 unknown_1a | u32 unknown_1e | u8 unknown_22

`use_condition`, `icon_image_file` and `description` index the string table.
Layout 4 (client 3561 on) is the 37-byte entry above. Layout 3 (clients 2507
to 3537) and the older ones store `character_key` as a u16, which makes the
Layout 3 entry 35 bytes. Layout 2 (clients 1704
to 2503) ends after `description`, 26 bytes, and Layout 1 (clients 1680 to
1698) after `icon_image_file`, 22 bytes. A file is read with the first layout,
in client order, whose kits end where the string table starts. A field an
older entry lacks is None, its text empty. Layouts in
docs/file-formats/bss/itembuildkit_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_structs
from _common.pabr_strings import (
    HEADER_SIZE,
    U32_SIZE,
    check_rows_end,
    checked_string_table_start,
    read_string_table,
    string_at,
)
from _common.record_reader import RecordReader


FILE_NAME = "itembuildkit.bss"

_COUNT = struct.Struct("<I")
_ENTRY_FIELDS = (
    "item_key",
    "character_key",
    "use_condition",
    "contents_event_type",
    "contents_event_param1",
    "icon_image_file",
    "description",
    "unknown_1a",
    "unknown_1e",
    "unknown_22",
)
# Each string index field and the record field that holds its text.
STRING_FIELDS = (
    ("use_condition", "use_condition_text"),
    ("icon_image_file", "icon_image_file_text"),
    ("description", "description_kr"),
)


@dataclass(frozen=True)
class EntryLayout:
    """One documented Entry shape. `number` is its Layout N in the doc."""

    number: int
    entry: struct.Struct
    # The fields `entry` unpacks, in file order: the first ones of `_ENTRY_FIELDS`.
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


def _fields_through(last: str) -> tuple[str, ...]:
    return _ENTRY_FIELDS[: _ENTRY_FIELDS.index(last) + 1]


# Newest first. Client 3561 widened character_key. Client 1704 added description,
# client 2507 the three unknowns.
LAYOUTS = (
    EntryLayout(4, struct.Struct("<IIIIIIIIIB"), _ENTRY_FIELDS, (ClientRange(WIDE_KEY_CLIENT),)),
    EntryLayout(3, struct.Struct("<IHIIIIIIIB"), _ENTRY_FIELDS, (ClientRange(2507, LAST_NARROW_KEY_CLIENT),)),
    EntryLayout(2, struct.Struct("<IHIIIII"), _fields_through("description"), (ClientRange(1704, 2503),)),
    EntryLayout(1, struct.Struct("<IHIIII"), _fields_through("icon_image_file"), (ClientRange(1680, 1698),)),
)
assert [layout.entry.size for layout in LAYOUTS] == [37, 35, 26, 22]


def parse_itembuildkit_entries(data: bytes) -> list[dict]:
    """Every entry of every kit in file order, with the texts its string indexes name.

    Raises ValueError on a bad magic or trailer, or when in no layout the
    kits stay inside the string table and end where it starts.
    """
    end = checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)
    entries = parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_kits(data, end, layout))
    return [_with_texts(entry, strings) for entry in entries]


def _read_kits(data: bytes, end: int, layout: EntryLayout) -> list[dict]:
    """Every entry under `layout`. Raises ValueError where the layout breaks."""
    reader = RecordReader(data, HEADER_SIZE - U32_SIZE, end, FILE_NAME)
    (kit_count,) = reader.unpack(_COUNT)
    entries = [
        entry
        for _ in range(kit_count)
        for entry in read_counted_structs(reader, layout.entry, layout.fields, f"{FILE_NAME} kit")
    ]
    check_rows_end(data, reader.pos, f"{FILE_NAME} kits")
    return entries


def _with_texts(entry: dict, strings: list[str]) -> dict:
    """`entry` with every field of `_ENTRY_FIELDS` (None where its layout lacks it) and the string texts."""
    full = {field: entry.get(field) for field in _ENTRY_FIELDS}
    return {**full, **{text: _text(strings, full[index]) for index, text in STRING_FIELDS}}


def _text(strings: list[str], index: int | None) -> str:
    return "" if index is None else string_at(strings, index)
