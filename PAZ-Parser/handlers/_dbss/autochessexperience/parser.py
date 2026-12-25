"""`autochessexperience.dbss`: the experience each auto chess level needs.

    u32 count | count x (u32 level | i64 need_exp)

`autochessexperienceoffset.dbss` (u32 count, then u32 level, offset and size
per row) points at the row start. Layout in
docs/file-formats/dbss/autochessexperience_dbss.md.
"""

from __future__ import annotations

import struct

from _common.counted_rows import parse_counted_rows


FILE_NAME = "autochessexperience.dbss"
KEY_FIELD = "level"

ROW = struct.Struct("<Iq")
FIELDS = (KEY_FIELD, "need_exp")


def parse_autochessexperience_records(data: bytes) -> list[dict]:
    """Every level, in file order. Raises ValueError when the count does not fit the file size."""
    return parse_counted_rows(data, ROW, FIELDS, FILE_NAME)
