"""`restrictcontentsregion.dbss`: the functions a region turns off.

    u32 count | count x (u16 region_key | u16 region_key_dup | u8 x 9)

The first eight bytes are the `Ban_*` flags of the `Ban_Function` sheet, the
ninth (`unknown_0c`, Layout 2, client 1794 on) is unknown. Layout 1 rows
(clients 1602 to 1790) end after the eight flags. A file is read with the
first layout, in client order, whose rows fill it.
`restrictcontentsregionoffset.dbss` (u32 count, then u16 region key, offset
and size per row) points 2 bytes into each row, at `region_key_dup`. Both
layouts in docs/file-formats/dbss/restrictcontentsregion_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, client_order
from _common.counted_rows import parse_counted_rows
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows


FILE_NAME = "restrictcontentsregion.dbss"
OFFSET_FILE = "restrictcontentsregionoffset.dbss"
KEY_FIELD = "region_key"

# The functions in file order: `Ban_Maid` to `Ban_MiniMap` of the sheet.
BAN_FIELDS = (
    "ban_maid",
    "ban_world_map",
    "ban_character_change",
    "ban_muster",
    "ban_camp",
    "ban_compass",
    "ban_item_map",
    "ban_mini_map",
)

_KEY_FIELDS = (KEY_FIELD, "region_key_dup")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape; `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs); they only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 1794 added unknown_0c.
LAYOUTS = (
    RowLayout(2, struct.Struct("<HH9B"), (*_KEY_FIELDS, *BAN_FIELDS, "unknown_0c"), (ClientRange(1794),)),
    RowLayout(1, struct.Struct("<HH8B"), (*_KEY_FIELDS, *BAN_FIELDS), (ClientRange(1602, 1790),)),
)


def parse_restrictcontentsregion_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order) whose rows fill the file.

    Layout 1 rows have no `unknown_0c`. Raises ValueError when no layout's rows fill the file.
    """
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return parse_counted_rows(data, layout.row, layout.fields, FILE_NAME)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{FILE_NAME} fits no known layout ({'; '.join(breaks)})")


def parse_restrictcontentsregionoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
