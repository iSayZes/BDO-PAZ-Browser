"""`possiblefusionpet.bss`: the pets of each fusion key.

No PABR magic and no trailer:

    u32 count | Row[count] (u8 variant | u8 species | u8 unknown_02 | u8 tier | pet_id)

The four key bytes are the fusion key of `pet.dbss`; the rows are sorted by
it read as a u32. `pet_id` is a u32 in Layout 2 (client 3561 on) and a u16 in
Layout 1. Layouts in docs/file-formats/bss/possiblefusionpet_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import counted_row_values
from _dbss.pet.joins import fusion_key


FILE_NAME = "possiblefusionpet.bss"

LAYOUTS = character_key_layouts(2, first_client=1226)


def parse_possiblefusionpet_records(data: bytes) -> list[dict]:
    """Every row in file order, with its fusion key as one u32 (`fusion_key`).

    Raises ValueError when the file is shorter or longer than its count says
    under both layouts.
    """
    rows = parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: counted_row_values(data, struct.Struct(f"<BBBB{layout.code}"), FILE_NAME),
    )
    return [
        {
            "variant": variant,
            "species": species,
            "unknown_02": unknown_02,
            "tier": tier,
            "pet_id": pet_id,
            "fusion_key": fusion_key(variant, species, unknown_02, tier),
        }
        for variant, species, unknown_02, tier, pet_id in rows
    ]
