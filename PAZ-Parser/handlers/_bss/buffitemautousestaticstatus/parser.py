"""`buffitemautousestaticstatus.bss`: the items the Fairy's auto-use of buff items can use, by category.

    PABR | u32 row_count | row_count x row | string table
    | u32 table_start | u32 0
    row: u32 category_key | u32 item_key | u8 unknown_08

Layout 3 (client 2583 on) has 9-byte rows, Layout 2 (clients 1969 to 2575)
8-byte rows without `unknown_08`, which is None there. Layout 1 (client 1945) has
5-byte rows: u32 item_key | u8 category_index, where the index is the later
`category_key` minus 1, so its records hold the key. See
docs/file-formats/bss/buffitemautousestaticstatus_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "buffitemautousestaticstatus.bss"
KEY_FIELD = "item_key"

_CATEGORY_FIELD = "category_key"
_CATEGORY_INDEX_FIELD = "category_index"
_FLAG_FIELD = "unknown_08"
# The first `category_key`. Layout 1 counts the same categories from 0.
_FIRST_CATEGORY_KEY = 1


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    RowLayout(3, struct.Struct("<IIB"), (_CATEGORY_FIELD, KEY_FIELD, _FLAG_FIELD), (ClientRange(2583),)),
    RowLayout(2, struct.Struct("<II"), (_CATEGORY_FIELD, KEY_FIELD), (ClientRange(1969, 2575),)),
    RowLayout(1, struct.Struct("<IB"), (KEY_FIELD, _CATEGORY_INDEX_FIELD), (ClientRange(1945, 1945),)),
)


def parse_buffitemautouse_records(data: bytes) -> list[dict]:
    """Every row in file order.

    Raises ValueError on a bad magic, or when the rows of no layout end where
    the string table starts.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    """Every row under `layout`. Raises ValueError when they do not fill the file."""
    return [
        _record(dict(zip(layout.fields, layout.row.unpack_from(data, start), strict=True)))
        for start in fixed_row_offsets(data, layout.row.size, FILE_NAME)
    ]


def _record(row: dict[str, int]) -> dict[str, int | None]:
    """The fields of the newest layout, from a row of any layout."""
    if _CATEGORY_INDEX_FIELD in row:
        category_key = row[_CATEGORY_INDEX_FIELD] + _FIRST_CATEGORY_KEY
    else:
        category_key = row[_CATEGORY_FIELD]
    return {_CATEGORY_FIELD: category_key, KEY_FIELD: row[KEY_FIELD], _FLAG_FIELD: row.get(_FLAG_FIELD)}
