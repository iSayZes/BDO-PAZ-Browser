"""`barter_npclist.bss`: the barter NPC of each barter region.

    PABR | u32 count | count x (u16 barter_region_key, character_id)
    | u32 0 (empty string table) | u32 string_table_start | u32 0

`character_id` is a u32 in Layout 2 (client 3561 on) and a u16 in Layout 1.
Full layouts in docs/file-formats/bss/barter_npclist_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "barter_npclist.bss"

LAYOUTS = character_key_layouts(2, first_client=1239)


def parse_barter_npclist_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order,
    whose rows end where the trailer says the string table starts.

    Raises ValueError on a missing magic or when neither layout fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, struct.Struct(f"<H{layout.code}")))


def _read_rows(data: bytes, row: struct.Struct) -> list[dict]:
    records: list[dict] = []
    for pos in fixed_row_offsets(data, row.size, FILE_NAME):
        barter_region_key, character_id = row.unpack_from(data, pos)
        records.append({"barter_region_key": barter_region_key, "character_id": character_id})
    return records
