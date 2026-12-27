"""`tutorial.bss`: the Black Spirit guide steps of the in-game tutorials.

    PABR | u32 row_count | row_count x row | string table | u32 table_start | u32 0
    row: u16 tutorial_index | u16 tutorial_type | u32 start_condition_ref
         | u32 complete_condition_ref | u64 start_event_count
         | u32[start_event_count] start_event_keys
         | u32 title_ref | u32 desc_ref | u32 image_path_ref | u32 base_pos_panel_hash
         | f32[2] pos | f32[2] pan | u32 attr | u8 use_skip
         | u16 accept_tutorial_type | u8 not_input
         | u64 allow_key_count | u32[allow_key_count] allow_keys
         | u8 use_popup

The `*_ref` fields index the string table; the records hold their text.
`tutorial_type` and `tutorial_index` are the Lua `TutorialKey(type, index)`;
a tutorial runs its steps from index 0 up. Layout 3 (client 1717) has no
`use_popup`. Layouts 2 and 1 (clients 1710 and 1704) are other rows this parser
does not read. Layouts in docs/file-formats/bss/tutorial_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "tutorial.bss"

_ROW_COUNT_AT = 4
_HEAD = struct.Struct("<HHIIQ")
# title to not_input, then the u64 allow_key_count
_BODY = struct.Struct("<IIII2f2fIBHBQ")
_U8 = struct.Struct("<B")
_KEY_SIZE = 4


@dataclass(frozen=True)
class TutorialLayout:
    """One documented row. `number` is its Layout N in the doc."""

    number: int
    has_use_popup: bool
    # The doc's Versions table. The ranges only order the tries.
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    TutorialLayout(4, True, (ClientRange(1725),)),
    TutorialLayout(3, False, (ClientRange(1717, 1717),)),
)


def _read_keys(reader: RecordReader, count: int, name: str) -> list[int]:
    if count * _KEY_SIZE > reader.remaining():
        raise ValueError(f"{FILE_NAME} {name} count {count:,} at 0x{reader.pos - 8:X} runs past the rows")
    return list(reader.unpack(struct.Struct(f"<{count}I")))


def _read_row(reader: RecordReader, strings: list[str], layout: TutorialLayout) -> dict:
    tutorial_index, tutorial_type, start_condition, complete_condition, event_count = reader.unpack(_HEAD)
    start_event_keys = _read_keys(reader, event_count, "start event")
    (
        title, desc, image_path, base_pos_panel_hash, pos_x, pos_y, pan_x, pan_y, attr,
        use_skip, accept_tutorial_type, not_input, allow_key_count,
    ) = reader.unpack(_BODY)
    allow_keys = _read_keys(reader, allow_key_count, "allow key")
    use_popup = reader.unpack(_U8)[0] if layout.has_use_popup else None
    return {
        "tutorial_type": tutorial_type,
        "tutorial_index": tutorial_index,
        "start_condition": string_at(strings, start_condition),
        "complete_condition": string_at(strings, complete_condition),
        "start_event_keys": start_event_keys,
        "title_kr": string_at(strings, title),
        "desc_kr": string_at(strings, desc),
        "image_path": string_at(strings, image_path),
        "base_pos_panel_hash": base_pos_panel_hash,
        "pos": [pos_x, pos_y],
        "pan": [pan_x, pan_y],
        "attr": attr,
        "use_skip": use_skip,
        "accept_tutorial_type": accept_tutorial_type,
        "not_input": not_input,
        "allow_keys": allow_keys,
        "use_popup": use_popup,
    }


def _parse(data: bytes, rows_end: int, strings: list[str], layout: TutorialLayout) -> list[dict]:
    reader = RecordReader(data, HEADER_SIZE, rows_end, FILE_NAME)
    records = [_read_row(reader, strings, layout) for _ in range(u32(data, _ROW_COUNT_AT))]
    check_rows_end(data, reader.pos, f"{FILE_NAME} rows")
    return records


def parse_tutorial_records(data: bytes) -> tuple[list[dict], list[str]]:
    """Every step in file order, and the string table.

    Raises ValueError on a bad magic, or, naming where each layout broke,
    when no layout ends where the string table starts.
    """
    rows_end = checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)
    records = parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse(data, rows_end, strings, layout))
    return records, strings
