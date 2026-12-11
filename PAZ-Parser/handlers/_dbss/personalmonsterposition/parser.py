"""`personalmonsterposition.dbss`: the spawn points of the Dark Rift bosses.

    u32 count | count x (u32 position_index | f32 x, y, z | f32 spawn_distance | u16 unknown_14)

That is Layout 2 (client 2134 on). Layout 1 (clients 1280 to 2130) has no
`unknown_14`, so a row is 20 bytes and `unknown_14` is None. Nothing in the
file names its layout, so it is read with the first layout, in client order,
whose rows end at the last byte.
`personalmonsterpositionoffset.dbss` (u32 count, then u32 index, offset and
size per row) points at the row start. Layouts in
docs/file-formats/dbss/personalmonsterposition_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import parse_counted_rows
from _common.pabr_offset import PabrOffsetRow, parse_bare_u32_offset_rows


FILE_NAME = "personalmonsterposition.dbss"
OFFSET_FILE = "personalmonsterpositionoffset.dbss"
KEY_FIELD = "position_index"

_SHARED_FIELDS = (KEY_FIELD, "x", "y", "z", "spawn_distance")
_FIELDS = (*_SHARED_FIELDS, "unknown_14")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2134 added unknown_14.
LAYOUTS = (
    RowLayout(2, struct.Struct("<IffffH"), _FIELDS, (ClientRange(2134),)),
    RowLayout(1, struct.Struct("<Iffff"), _SHARED_FIELDS, (ClientRange(1280, 2130),)),
)


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    # None for the field a Layout 1 row lacks.
    return [{**dict.fromkeys(_FIELDS), **row} for row in parse_counted_rows(data, layout.row, layout.fields, FILE_NAME)]


def parse_personalmonsterposition_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def parse_personalmonsterpositionoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_u32_offset_rows(data)
