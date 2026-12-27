"""`stringtable.bss`: the client's named UI string sheets.

A PABR file of sheets, then the shared counted string table and trailer:

    PABR | u32 sheet_count | sheet_count x sheet | string table | trailer
    sheet: u32 sheet_hash | u32 name_ref | u32 row_count
           | row_count x (u32 key_hash | u32 key_ref | u32 value_ref | u32 0)

`key_hash` is the LOC type 37 `str_id1` of the key, and the sheet fixes
`str_id2` (`GAME` = 1). That is Layout 3 (client 1286 on). Layout 2 (clients
805 to 1280) has no u32 at the end of a row, and Layout 1 (clients 435 to 794)
has no PABR magic and stores each string in place:

    u32 sheet_count | sheet_count x sheet
    sheet: u32 sheet_hash | str16 name | u32 row_count
           | row_count x (u32 key_hash | str16 key | str16 value)

A PABR file is read with the first layout, in client order, whose sheets end
where the string table starts. Layouts in
docs/file-formats/bss/stringtable_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Iterable, Iterator
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import check_rows_end, read_string_table, string_at
from _common.record_reader import RecordReader

FILE_NAME = "stringtable.bss"
_MAGIC = b"PABR"
_U32 = struct.Struct("<I")
_SHEET_HEADER = struct.Struct("<III")


@dataclass(frozen=True)
class SheetLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    # One row of a PABR file, None where the rows hold their strings in place.
    row: struct.Struct | None
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    SheetLayout(3, struct.Struct("<IIII"), (ClientRange(1286),)),
    SheetLayout(2, struct.Struct("<III"), (ClientRange(805, 1280),)),
    SheetLayout(1, None, (ClientRange(435, 794),)),
)

GAME_SHEET = "GAME"
# LOC type 37 str_id2 of the GAME sheet's keys.
GAME_SHEET_LOC_ID2 = 1

# The sheet of the UI panel resources (`PANEL_*` keys).
RESOURCE_SHEET = "RESOURCE"

# LOC type 37 str_id2 of every sheet's keys, by sheet name (stringtable_bss.md).
SHEET_LOC_ID2 = {
    "CUTSCENE": 0,
    GAME_SHEET: GAME_SHEET_LOC_ID2,
    RESOURCE_SHEET: 2,
    "ACTIONCHART": 3,
    "TOOL": 4,
    "WEB": 5,
    "SymbolNo": 6,
    "IMAGESLIDE": 7,
}


@dataclass(frozen=True)
class StringRow:
    """One keyed UI string: its sheet, key, key hash and Korean text."""

    sheet: str
    key_hash: int
    key: str
    value: str


@dataclass(frozen=True)
class _Sheet:
    """A sheet and its `(key hash, key, value)` rows."""

    sheet_hash: int
    name: str
    rows: Iterable[tuple[int, str, str]]


def _resolved_rows(rows: bytes, row: struct.Struct, strings: list[str]) -> Iterator[tuple[int, str, str]]:
    for key_hash, key_ref, value_ref, *_ in row.iter_unpack(rows):
        yield key_hash, string_at(strings, key_ref), string_at(strings, value_ref)


def _pabr_sheets(data: bytes, strings: list[str], row: struct.Struct) -> list[_Sheet]:
    """The sheets of a PABR file with `row` rows. Raises ValueError unless they end at the string table."""
    (sheet_count,) = _U32.unpack_from(data, len(_MAGIC))
    pos = len(_MAGIC) + _U32.size
    sheets: list[_Sheet] = []
    for _ in range(sheet_count):
        if pos + _SHEET_HEADER.size > len(data):
            raise ValueError(f"stringtable sheet header at 0x{pos:X} runs past the file")
        sheet_hash, name_ref, row_count = _SHEET_HEADER.unpack_from(data, pos)
        pos += _SHEET_HEADER.size
        rows_end = pos + row_count * row.size
        if rows_end > len(data):
            raise ValueError(f"stringtable sheet at 0x{pos:X} runs past the file")
        sheets.append(_Sheet(sheet_hash, string_at(strings, name_ref), _resolved_rows(data[pos:rows_end], row, strings)))
        pos = rows_end
    check_rows_end(data, pos, f"{FILE_NAME} sheets")
    return sheets


def _inline_sheets(data: bytes) -> list[_Sheet]:
    """The sheets of a file without a string table. Raises ValueError unless they fill the file."""
    reader = RecordReader(data, 0, len(data), FILE_NAME)

    def read_u32() -> int:
        return reader.unpack(_U32)[0]

    sheets: list[_Sheet] = []
    for _ in range(read_u32()):
        sheet_hash, name = read_u32(), reader.text(wide=True)
        rows = [(read_u32(), reader.text(wide=True), reader.text(wide=True)) for _ in range(read_u32())]
        sheets.append(_Sheet(sheet_hash, name, rows))
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} sheets end at 0x{reader.pos:X}, the file at 0x{len(data):X}")
    return sheets


def _sheets(data: bytes) -> list[_Sheet]:
    """Every sheet in file order. Raises ValueError, naming where each layout broke, when none fits."""
    is_pabr = data.startswith(_MAGIC)
    strings = read_string_table(data) if is_pabr else []

    def parse(layout: SheetLayout) -> list[_Sheet]:
        if is_pabr != (layout.row is not None):
            raise ValueError(f"the file {'starts' if is_pabr else 'does not start'} with PABR")
        return _inline_sheets(data) if layout.row is None else _pabr_sheets(data, strings, layout.row)

    return parse_with_layouts(LAYOUTS, FILE_NAME, parse)


def parse_rows(data: bytes) -> list[StringRow]:
    """Every row of every sheet, in file order."""
    return [
        StringRow(sheet.name, key_hash, key, value) for sheet in _sheets(data) for key_hash, key, value in sheet.rows
    ]


def parse_sheet_key_hashes(data: bytes, sheet_names: Iterable[str]) -> dict[str, dict[str, int]]:
    """`sheet -> {key -> key_hash}` for the named sheets; absent sheets map to {}."""
    wanted = set(sheet_names)
    found = {sheet.name: {key: key_hash for key_hash, key, _ in sheet.rows} for sheet in _sheets(data) if sheet.name in wanted}
    return {name: found.get(name, {}) for name in wanted}


def parse_key_hashes(data: bytes, sheet_name: str) -> dict[str, int]:
    """`key -> key_hash` for every row of one sheet; empty when it is absent."""
    return parse_sheet_key_hashes(data, (sheet_name,))[sheet_name]


def parse_sheet_hashes(data: bytes) -> dict[str, int]:
    """`sheet name -> sheet_hash` in file order."""
    return {sheet.name: sheet.sheet_hash for sheet in _sheets(data)}
