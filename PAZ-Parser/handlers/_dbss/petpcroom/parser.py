"""`petpcroom.dbss`: the three equip skills of each PC room pet.

    u32 count | count x (pet_id | u32 equip_skill_id_0 | u32 equip_skill_id_1
                     | u32 equip_skill_id_2)

`pet_id` is a `pet.dbss` key and each `equip_skill_id_*` a Section 1
`equip_skill_id` of `petequipskill.bss`. `petpcroomoffset.dbss` points at
each row's key, so the walk from the start needs no index. `pet_id` is a u32
in Layout 2 (client 3561 on) and a u16 in Layout 1. Layouts in
docs/file-formats/dbss/petpcroom_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import parse_counted_rows


FILE_NAME = "petpcroom.dbss"
OFFSET_FILE = "petpcroomoffset.dbss"

# One per Skillindex_0 to Skillindex_2 column of the Pet_PcRoom_Table sheet.
SKILL_FIELDS = ("equip_skill_id_0", "equip_skill_id_1", "equip_skill_id_2")

LAYOUTS = character_key_layouts(2, first_client=1261)


def parse_petpcroom_records(data: bytes) -> list[dict]:
    """Every row, in file order.

    Raises ValueError when under neither layout the file is the row count
    followed by exactly that many rows.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: parse_counted_rows(
            data, struct.Struct(f"<{layout.code}3I"), ("pet_id", *SKILL_FIELDS), FILE_NAME
        ),
    )
