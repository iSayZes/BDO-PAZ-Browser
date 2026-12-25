"""`characteraudioradius.dbss`: the sound radius of a few characters.

    u32 count | count x (character_key | f32 sound_radius)

`characteraudioradiusoffset.dbss` points at each row's `character_key`, so
the walk from the start needs no index. `character_key` is a u32 in Layout 2
(client 3561 on) and a u16 in Layout 1. Layouts in
docs/file-formats/dbss/characteraudioradius_dbss.md.
"""

from __future__ import annotations

import struct

from _common.binary import whole_float
from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import counted_row_values


FILE_NAME = "characteraudioradius.dbss"
OFFSET_FILE = "characteraudioradiusoffset.dbss"

LAYOUTS = character_key_layouts(2, first_client=1416)


def parse_characteraudioradius_records(data: bytes) -> list[dict]:
    """Every row, in file order.

    Raises ValueError when the file is not the row count followed by exactly
    that many rows of either layout.
    """
    rows = parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: counted_row_values(data, struct.Struct(f"<{layout.code}f"), FILE_NAME),
    )
    return [
        {"character_key": character_key, "sound_radius": whole_float(sound_radius)}
        for character_key, sound_radius in rows
    ]
