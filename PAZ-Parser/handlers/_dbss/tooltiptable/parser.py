"""`tooltiptable.dbss`: the lines skill and item tooltips are built from.

    PABR | Section[..table_start] | string table | u32 table_start | u32 0
    Section: u32 row_count | row_count x Row
    Row (21 bytes): u32 key_hash | u32 format_ref | u32 param_count
        | u8 tooltip_type | u32 text_no | u32 icon_flags

Section `n` holds the rows of tooltip type `n`; `format_ref` indexes the
string table. `tooltiptableoffset.dbss` has the same frame, with 12-byte
index rows (u32 key_hash, i64 data_offset) and an empty string table. That is
Layout 2 (client 1324 on). The 17-byte rows of Layout 1 (clients 1230 to 1321)
have no `icon_flags`. Layouts in docs/file-formats/dbss/tooltiptable_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Iterator
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.inline_text import decode_inline_text
from _common.pabr_strings import checked_string_table_start, read_string_table, string_at


FILE_NAME = "tooltiptable.dbss"
OFFSET_FILE = "tooltiptableoffset.dbss"

_MAGIC_SIZE = 4
_COUNT_SIZE = 4
_INDEX_ROW = struct.Struct("<Iq")


@dataclass(frozen=True)
class TooltipLayout:
    """One documented Row. `number` is its Layout N in the doc."""

    number: int
    # The values after `text_no` are `icon_flags`, or nothing.
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    TooltipLayout(2, struct.Struct("<IIIBII"), (ClientRange(1324),)),
    TooltipLayout(1, struct.Struct("<IIIBI"), (ClientRange(1230, 1321),)),
)


def _section_rows(data: bytes, row_size: int, file_name: str) -> Iterator[tuple[int, int]]:
    """(section number, row start) of every row, section by section.

    Raises ValueError on a bad magic or trailer, or when the sections do not
    end where the string table starts.
    """
    end = checked_string_table_start(data, file_name)
    pos = _MAGIC_SIZE
    section = 0
    while pos < end:
        if pos + _COUNT_SIZE > end:
            raise ValueError(f"{file_name} section {section} count at 0x{pos:X} runs into the string table")
        count = u32(data, pos)
        rows_start = pos + _COUNT_SIZE
        pos = rows_start + count * row_size
        if pos > end:
            raise ValueError(
                f"{file_name} section {section} declares {count:,} rows that run past "
                f"the string table at 0x{end:X}"
            )
        for row_start in range(rows_start, pos, row_size):
            yield section, row_start
        section += 1
    if pos != end:
        raise ValueError(f"{file_name} sections end at 0x{pos:X} but the string table starts at 0x{end:X}")


def parse_tooltip_records(data: bytes) -> list[dict]:
    """Every row in file order, with its Korean text. `icon_flags` is 0 in Layout 1.

    Raises ValueError when under no layout the sections end at the string
    table, or when a string runs past it.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout.row))


def _read_rows(data: bytes, row: struct.Struct) -> list[dict]:
    row_starts = [row_start for _section, row_start in _section_rows(data, row.size, FILE_NAME)]
    strings = read_string_table(data)
    records: list[dict] = []
    for row_start in row_starts:
        key_hash, format_ref, param_count, tooltip_type, text_no, *icons = row.unpack_from(data, row_start)
        records.append({
            "key_hash": key_hash,
            "format_ref": format_ref,
            "format_kr": decode_inline_text(string_at(strings, format_ref)),
            "param_count": param_count,
            "tooltip_type": tooltip_type,
            "text_no": text_no,
            "icon_flags": icons[0] if icons else 0,
        })
    return records


def parse_tooltip_offset_rows(data: bytes) -> list[dict]:
    """Every index row in file order: its section (the tooltip type), key hash and row offset.

    Raises ValueError like `_section_rows()`.
    """
    records: list[dict] = []
    for section, row_start in _section_rows(data, _INDEX_ROW.size, OFFSET_FILE):
        key_hash, data_offset = _INDEX_ROW.unpack_from(data, row_start)
        records.append({
            "tooltip_type": section,
            "key_hash": key_hash,
            "data_offset": data_offset,
        })
    return records


def icon_bits(icon_flags: int) -> list[int]:
    """The set bits of `icon_flags`, lowest first."""
    return [bit for bit in range(icon_flags.bit_length()) if icon_flags >> bit & 1]
