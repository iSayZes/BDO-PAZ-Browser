"""`autochessbuff.dbss`: the team effects of the auto chess minigame.

    u32 count | count x row
    row: u32 index | str16 effect_name_kr | str16 description_kr
         | str16 condition | u16 skill_no

`autochessbuffoffset.dbss` (u32 count, then u32 key, offset and size per row)
points at the row start. Layout in docs/file-formats/dbss/autochessbuff_dbss.md.
"""

from __future__ import annotations

import struct

from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "autochessbuff.dbss"
KEY_FIELD = "index"

_INDEX = struct.Struct("<I")
_SKILL_NO = struct.Struct("<H")


def _read_row(reader: RecordReader) -> dict:
    (index,) = reader.unpack(_INDEX)
    effect_name_kr, description_kr, condition = (reader.text(wide=True) for _ in range(3))
    (skill_no,) = reader.unpack(_SKILL_NO)
    return {
        KEY_FIELD: index,
        "effect_name_kr": effect_name_kr,
        "description_kr": description_kr,
        "condition": condition,
        "skill_no": skill_no,
    }


def parse_autochessbuff_records(data: bytes) -> list[dict]:
    """Every effect, in file order.

    Raises ValueError when a row runs past the end of the file or bytes are
    left after the last row.
    """
    return read_counted_records(data, _read_row, FILE_NAME)
