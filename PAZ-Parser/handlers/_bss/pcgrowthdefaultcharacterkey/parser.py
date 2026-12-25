"""`pcgrowthdefaultcharacterkey.bss`: one character key next to the class tables.

    PABR | character_key | string table (0 strings)
    | u32 string_table_start | u32 0

No row count: the key is the only row. It is a u32 in Layout 2 (client 3561 on),
so the string table starts at 0x08, and a u16 in Layout 1, where it starts at
0x06. Layouts in docs/file-formats/bss/pcgrowthdefaultcharacterkey_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import CHARACTER_KEY_LIMIT, character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_offset import PABR_MAGIC
from _common.pabr_strings import check_pabr, check_rows_end


FILE_NAME = "pcgrowthdefaultcharacterkey.bss"

LAYOUTS = character_key_layouts(2, first_client=1217)

_ROWS_START = len(PABR_MAGIC)


def parse_default_character_key(data: bytes) -> list[dict]:
    """The one record of the file, read with the first layout, in client order, that fits.

    Raises ValueError on a bad magic, or when under both layouts the string
    table does not start right after the key: then the file holds more than one.
    """
    check_pabr(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_key(data, struct.Struct(f"<{layout.code}")))


def _read_key(data: bytes, key: struct.Struct) -> list[dict]:
    check_rows_end(data, _ROWS_START + key.size, f"{FILE_NAME} character key")
    (character_key,) = key.unpack_from(data, _ROWS_START)
    if character_key >= CHARACTER_KEY_LIMIT:
        raise ValueError(f"{FILE_NAME} holds two u16 keys, not the u32 {character_key:,}")
    return [{"character_key": character_key}]
