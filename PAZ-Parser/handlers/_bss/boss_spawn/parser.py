"""`boss_spawn.bss`: the guild bosses of the Guild Boss Summon window.

    PABR | u32 count | count x row | empty string table | u32 table_start | u32 0
    row: u32 key | u32 boss_spawn_cost | u32 boss_spawn_kill_count
         | f32[3] position | u32 range
         | u32 boss_spawn_authority_count | u8[boss_spawn_authority_count] boss_spawn_authority

The key is the `BossSpawnKey` that `boss_spawnlevel.bss` groups by. That is
Layout 3 (client 1426 on). A Layout 2 row (clients 1276 to 1421) is 29 bytes:
a u8 `boss_max_spawn_count` follows `boss_spawn_kill_count` and there is no
authority list. A Layout 1 row (clients 1256 to 1267) ends after that byte.
A field a layout lacks is None. Nothing in the file names its layout, so it is
read with the first layout, in client order, whose rows end where the string
table starts. Layouts in docs/file-formats/bss/boss_spawn_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_values
from _common.pabr_strings import read_pabr_records
from _common.record_reader import RecordReader


FILE_NAME = "boss_spawn.bss"

_HEAD_FIELDS = ("key", "boss_spawn_cost", "boss_spawn_kill_count")
_PLACE_FIELDS = ("x", "y", "z", "range")
_MAX_COUNT_FIELD = "boss_max_spawn_count"
_FIELDS = (*_HEAD_FIELDS, _MAX_COUNT_FIELD, *_PLACE_FIELDS)
_FLAG = struct.Struct("<B")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # The fixed fields, and the authority flags after them.
    row: struct.Struct
    fields: tuple[str, ...]
    has_authority: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 1276 added the position and range, client 1426 put the
# authority flags in place of boss_max_spawn_count.
LAYOUTS = (
    RowLayout(3, struct.Struct("<III3fI"), (*_HEAD_FIELDS, *_PLACE_FIELDS), True, (ClientRange(1426),)),
    RowLayout(2, struct.Struct("<IIIB3fI"), _FIELDS, False, (ClientRange(1276, 1421),)),
    RowLayout(1, struct.Struct("<IIIB"), (*_HEAD_FIELDS, _MAX_COUNT_FIELD), False, (ClientRange(1256, 1267),)),
)


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    values = dict(zip(layout.fields, reader.unpack(layout.row), strict=True))
    authority = read_counted_values(reader, _FLAG, "boss_spawn_authority") if layout.has_authority else None
    return {
        **dict.fromkeys(_FIELDS),
        **values,
        "boss_spawn_authority_count": None if authority is None else len(authority),
        "boss_spawn_authority": authority,
    }


def parse_boss_spawn_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end where the string table starts.

    Raises ValueError on a bad magic, or, naming where each layout broke,
    when no layout fits.
    """
    return parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: read_pabr_records(data, lambda reader: _read_row(reader, layout), FILE_NAME)
    )
