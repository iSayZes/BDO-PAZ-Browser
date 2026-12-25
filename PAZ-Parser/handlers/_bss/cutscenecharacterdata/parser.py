"""`cutscenecharacterdata.bss`: the character keys set aside as cutscene actors.

    PABR | u32 count | character_key x count | string table (0 strings)
    | u32 string_table_start | u32 0

`character_key` is a u32 in Layout 2 (client 3561 on) and a u16 in Layout 1.
Layouts in docs/file-formats/bss/cutscenecharacterdata_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "cutscenecharacterdata.bss"

LAYOUTS = character_key_layouts(2, first_client=1704)


def parse_cutscenecharacterdata_records(data: bytes) -> list[dict]:
    """Every character key in file order, read with the first layout, in client
    order, whose keys end where the string table starts.

    Raises ValueError on a missing magic or when neither layout fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_keys(data, struct.Struct(f"<{layout.code}")))


def _read_keys(data: bytes, key: struct.Struct) -> list[dict]:
    return [
        {"character_key": key.unpack_from(data, start)[0]}
        for start in fixed_row_offsets(data, key.size, FILE_NAME)
    ]
