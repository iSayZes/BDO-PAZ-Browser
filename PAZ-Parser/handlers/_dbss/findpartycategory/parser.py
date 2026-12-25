"""`findpartymaincategory.dbss` and `findpartysubcategory.dbss`: the party finder's categories.

    Layout 3 (clients 1280 to 2959): u32 row_count | row_count x Row
        Row: u32 category_key | str16 category_name_kr | u32 unknown_category_name_kr_00
    Layout 2 (1267 to 1276): the same without the last u32
    Layout 1 (1164 to 1261): a PABR `.bss`
        PABR | u32 row_count | row_count x (u32 category_key | u32 name_ref)
        | string table | u32 table_start | u32 0

The `*offset.dbss` files (u32 count, then u32 key, offset and size per row)
point at the row start. Full layout in
docs/file-formats/dbss/findpartycategory_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_u32_offset_rows
from _common.pabr_strings import fixed_row_offsets, read_string_table, string_at
from _common.record_reader import RecordReader


# The main and the sub category table, with their `.bss` form and their offset file.
MAIN_CATEGORY = "findpartymaincategory"
SUB_CATEGORY = "findpartysubcategory"
KEY_FIELD = "category_key"
NAME_FIELD = "category_name_kr"
TAIL_FIELD = "unknown_category_name_kr_00"

_U32 = struct.Struct("<I")
# u32 category_key | u32 name_ref
_REF_ROW = struct.Struct("<II")


@dataclass(frozen=True)
class CategoryLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    is_pabr: bool
    has_tail: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    CategoryLayout(3, is_pabr=False, has_tail=True, clients=(ClientRange(1280, 2959),)),
    CategoryLayout(2, is_pabr=False, has_tail=False, clients=(ClientRange(1267, 1276),)),
    CategoryLayout(1, is_pabr=True, has_tail=False, clients=(ClientRange(1164, 1261),)),
)


def _read_ref_rows(data: bytes, file_name: str) -> list[dict]:
    starts = fixed_row_offsets(data, _REF_ROW.size, file_name)
    strings = read_string_table(data)
    rows = (_REF_ROW.unpack_from(data, start) for start in starts)
    return [{KEY_FIELD: key, NAME_FIELD: string_at(strings, name_ref), TAIL_FIELD: None} for key, name_ref in rows]


def _read_inline_row(reader: RecordReader, layout: CategoryLayout) -> dict:
    (category_key,) = reader.unpack(_U32)
    category_name = reader.text(wide=True)
    (tail,) = reader.unpack(_U32) if layout.has_tail else (None,)
    return {KEY_FIELD: category_key, NAME_FIELD: category_name, TAIL_FIELD: tail}


def _read_file(data: bytes, file_name: str, layout: CategoryLayout) -> list[dict]:
    if layout.is_pabr:
        return _read_ref_rows(data, file_name)
    return read_counted_records(data, lambda reader: _read_inline_row(reader, layout), file_name)


def parse_findparty_records(data: bytes, file_name: str) -> list[dict]:
    """Every row in file order, read with the first layout (in client order) that fits the file.

    The last u32 is None in the layouts without it. Raises ValueError, naming
    where each layout broke, when none fits.
    """
    return parse_with_layouts(LAYOUTS, file_name, lambda layout: _read_file(data, file_name, layout))


def parse_findparty_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_u32_offset_rows(data)
