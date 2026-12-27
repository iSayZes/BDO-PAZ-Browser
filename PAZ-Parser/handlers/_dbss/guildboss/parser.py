"""`guildboss.dbss`: skill EXP and guild funds per guild boss character.

    u32 count | count x (character_key | u8 is_linked | character_key_dup
                         | i32 skill_point_exp | i64 guild_money)

`guildbossoffset.dbss` points at each row's `is_linked`, so the walk from
the start needs no index. Both keys are u32 in Layout 3 (client 3561 on) and u16
in Layout 2 (1346 to 3537). A Layout 1 row (1276 to 1341) has one u16 key,
after `is_linked`. Layouts in docs/file-formats/dbss/guildboss_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import parse_counted_rows


FILE_NAME = "guildboss.dbss"
OFFSET_FILE = "guildbossoffset.dbss"


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


_REWARDS = ("skill_point_exp", "guild_money")
_FIELDS = ("character_key", "is_linked", "character_key_dup", *_REWARDS)

# Newest first.
LAYOUTS = (
    RowLayout(3, struct.Struct("<IBIiq"), _FIELDS, (ClientRange(3561),)),
    RowLayout(2, struct.Struct("<HBHiq"), _FIELDS, (ClientRange(1346, 3537),)),
    RowLayout(1, struct.Struct("<BHiq"), ("is_linked", "character_key", *_REWARDS), (ClientRange(1276, 1341),)),
)


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    return [{**dict.fromkeys(_FIELDS), **row} for row in parse_counted_rows(data, layout.row, layout.fields, FILE_NAME)]


def parse_guildboss_records(data: bytes) -> list[dict]:
    """Every row, in file order, read with the first layout, in client order,
    whose rows end at the last byte. A field a layout lacks is None. Raises
    ValueError when none does."""
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))
