"""`boss_spawn.bss`: the guild bosses of the Guild Boss Summon window.

    PABR | u32 count | count x 43-byte row | empty string table | u32 table_start | u32 0
    row: u32 key | u32 max_level | u32 | f32[3] position | u32 range | u32
         | u8 | u8 | 4 zero | u8 | zero | u8 | u8 | zero

The key is the `BossSpawnKey` that `boss_spawnlevel.bss` groups by. That is
Layout 2 (client 2134 on). A Layout 1 row (clients 1426 to 2107) is 40 bytes
and ends after the zero at +0x27, so `unknown_28` and `unknown_29` are None.
Nothing in the file names its layout, so it is read with the first layout, in
client order, whose rows end where the string table starts. Layouts in
docs/file-formats/bss/boss_spawn_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "boss_spawn.bss"

# The fields both layouts store.
_SHARED_FIELDS = (
    "key", "max_level", "unknown_08", "x", "y", "z", "range", "unknown_1c",
    "unknown_20", "unknown_21", "unknown_26",
)
_FIELDS = (*_SHARED_FIELDS, "unknown_28", "unknown_29")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2134 added the three bytes after +0x27.
LAYOUTS = (
    RowLayout(2, struct.Struct("<III3fIIBB4xBxBBx"), _FIELDS, (ClientRange(2134),)),
    RowLayout(1, struct.Struct("<III3fIIBB4xBx"), _SHARED_FIELDS, (ClientRange(1426, 2107),)),
)


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    records: list[dict] = []
    for offset in fixed_row_offsets(data, layout.row.size, FILE_NAME):
        values = dict(zip(layout.fields, layout.row.unpack_from(data, offset), strict=True))
        # None for the fields a Layout 1 row ends before.
        records.append({**dict.fromkeys(_FIELDS), **values})
    return records


def parse_boss_spawn_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end where the string table starts.

    Raises ValueError on a bad magic, or, naming where each layout broke,
    when no layout fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))
