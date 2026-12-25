"""`playercharacterstatic.bss`: the characters a player can play.

    PABR | u32 character_count | character_count x character_key
    | String Table (empty) | u32 string_table_start | u32 0

The keys are u32 in Layout 2 (client 3561 on) and u16 in Layout 1. Layouts in
docs/file-formats/bss/playercharacterstatic_bss.md.
"""

from __future__ import annotations

import struct

from _common.binary import u32
from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_pabr, check_rows_end


FILE_NAME = "playercharacterstatic.bss"
KEY_FIELD = "character_key"

LAYOUTS = character_key_layouts(2, first_client=1319)

_COUNT_OFFSET = 4


def parse_playercharacterstatic_records(data: bytes) -> list[dict]:
    """Every character key in file order, read with the first layout, in client
    order, whose keys end where the string table starts.

    Raises ValueError on a missing magic or when neither layout fits.
    """
    check_pabr(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_keys(data, struct.Struct(f"<{layout.code}")))


def _read_keys(data: bytes, key_struct: struct.Struct) -> list[dict]:
    rows_end = HEADER_SIZE + u32(data, _COUNT_OFFSET) * key_struct.size
    check_rows_end(data, rows_end, f"{FILE_NAME} keys")
    return [{KEY_FIELD: key} for (key,) in key_struct.iter_unpack(data[HEADER_SIZE:rows_end])]
