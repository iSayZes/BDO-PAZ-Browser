"""`guildboss.dbss`: skill EXP and guild funds per guild boss character.

    u32 count | count x (character_key | u8 unknown_02 | character_key_dup
                         | i32 skill_point_exp | i64 guild_money)

`guildbossoffset.dbss` points at each row's `unknown_02`, so the walk from
the start needs no index. Both keys are u32 in Layout 2 (client 3561 on) and u16
in Layout 1. Layouts in docs/file-formats/dbss/guildboss_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import parse_counted_rows


FILE_NAME = "guildboss.dbss"
OFFSET_FILE = "guildbossoffset.dbss"

LAYOUTS = character_key_layouts(2, first_client=1346)

_FIELDS = ("character_key", "unknown_02", "character_key_dup", "skill_point_exp", "guild_money")


def parse_guildboss_records(data: bytes) -> list[dict]:
    """Every row, in file order, read with the first layout, in client order,
    whose rows end at the last byte. Raises ValueError when neither does."""
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: parse_counted_rows(data, struct.Struct(f"<{layout.code}B{layout.code}iq"), _FIELDS, FILE_NAME),
    )
