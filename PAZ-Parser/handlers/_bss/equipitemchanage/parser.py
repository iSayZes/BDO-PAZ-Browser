"""`equipitemchanage.bss`: the season gear conversions, a Naru item to its Tuvala item.

    PABR | u32 row_count | row_count x 12-byte Row | String Table
    | u32 table_start | u32 0
    Row: u32 key | u32 from_item_key | u32 to_item_key

All three are packed item keys (`enchant_level << 24 | item_id`). `key` is the
map key of the client's `gc::EquipItemChangeStaticStatus` rows and equals
`from_item_key` on every row of client 1784. The live client ships the file
with no rows. Layout 1 in docs/file-formats/bss/equipitemchanage_bss.md.
"""

from __future__ import annotations

import struct

from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "equipitemchanage.bss"

_ROW = struct.Struct("<III")
_FIELDS = ("key", "from_item_key", "to_item_key")


def parse_equipitemchanage_records(data: bytes) -> list[dict]:
    """Every row in file order.

    Raises ValueError on a bad magic or when the rows do not end where the
    string table starts.
    """
    return [
        dict(zip(_FIELDS, _ROW.unpack_from(data, pos), strict=True))
        for pos in fixed_row_offsets(data, _ROW.size, FILE_NAME)
    ]
