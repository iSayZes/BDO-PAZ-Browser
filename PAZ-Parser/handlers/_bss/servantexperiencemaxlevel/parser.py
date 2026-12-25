"""`servantexperiencemaxlevel.bss`: the top level of each servant (mount or ship).

A u32 count, then `count` rows of (character_id, u16 max_level) up to the end
of the file, with no magic and no trailer. `character_id` is a u32 in Layout 2
(client 3561 on) and a u16 in Layout 1. Layouts in
docs/file-formats/bss/servantexperiencemaxlevel_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import parse_counted_rows


FILE_NAME = "servantexperiencemaxlevel.bss"

LAYOUTS = character_key_layouts(2, first_client=1230)
_FIELDS = ("character_id", "max_level")


def parse_servantexperiencemaxlevel_records(data: bytes) -> list[dict]:
    """One record per servant, in file order. Raises ValueError when the rows of neither layout fill the file."""
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: parse_counted_rows(data, struct.Struct(f"<{layout.code}H"), _FIELDS, FILE_NAME),
    )
