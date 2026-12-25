"""`pcroommaid.bss`: the character keys of the PC room maids and butlers.

No PABR magic, no trailer:

    u32 count | character_key[count]

The keys are u32 in Layout 2 (client 3561 on) and u16 in Layout 1. Layouts in docs/file-formats/bss/pcroommaid_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import parse_counted_rows


FILE_NAME = "pcroommaid.bss"

LAYOUTS = character_key_layouts(2, first_client=1230)


def parse_pcroommaid(data: bytes) -> list[dict]:
    """One record per character key, in file order.

    Raises ValueError when the file is too short for its count, or when under
    neither layout the keys end exactly at the end of the file.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: parse_counted_rows(data, struct.Struct(f"<{layout.code}"), ("character_key",), FILE_NAME),
    )
