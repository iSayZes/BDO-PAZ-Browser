"""`simplecommandtooltip.dbss`: the key combination text of each skill's simple command tooltip.

    u32 row_count | row_count x (u32 skill_key | str16 command_kr)

`simplecommandtooltipoffset.dbss` has no `PABR` magic: a u32 count, then u32
skill key, offset and size per row. Each offset points at the row start.
Layout 1 in docs/file-formats/dbss/simplecommandtooltip_dbss.md.
"""

from __future__ import annotations

import struct

from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "simplecommandtooltip.dbss"
OFFSET_FILE = "simplecommandtooltipoffset.dbss"
KEY_FIELD = "skill_key"

_KEY = struct.Struct("<I")


def _read_row(reader: RecordReader) -> dict:
    (key,) = reader.unpack(_KEY)
    return {KEY_FIELD: key, "command_kr": reader.text(wide=True)}


def parse_simplecommandtooltip_records(data: bytes) -> list[dict]:
    """Every row in file order.

    Raises ValueError when a row runs past the file or the rows end before it.
    """
    return read_counted_records(data, _read_row, FILE_NAME)
