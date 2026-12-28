"""`simplesequence.bss`: rows numbered within groups.

    u32 count | count x (u16 row_number | u16 group_key | u16 row_number_dup | u16 group_key_dup
                         | u16 group_key_dup2 | u16 row_number_dup2 | u8 unknown_0c)

The two halves repeat, then repeat again in swapped order. `key` on the records
is the u32 the first two make up, `group_key` in its high half. Layout 1 in
docs/file-formats/bss/simplesequence_bss.md.
"""

from __future__ import annotations

import struct

from _common.counted_rows import parse_counted_rows


FILE_NAME = "simplesequence.bss"

_GROUP_SHIFT = 16
# The four copies are skipped.
_ROW = struct.Struct("<HH8xB")
_FIELDS = ("row_number", "group_key", "unknown_0c")


def parse_simplesequence_records(data: bytes) -> list[dict]:
    """Every row in file order. Raises ValueError when the rows do not fill the file."""
    return [
        {"key": row["group_key"] << _GROUP_SHIFT | row["row_number"], **row}
        for row in parse_counted_rows(data, _ROW, _FIELDS, FILE_NAME)
    ]
