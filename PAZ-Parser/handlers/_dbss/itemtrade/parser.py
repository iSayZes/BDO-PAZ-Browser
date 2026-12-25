"""`itemtrade.dbss`: the character keys of every NPC that buys trade goods.

A u32 count, then `count` character keys and nothing else: no `PABR` magic
and no string table. A key is a u32 in Layout 2 (client 3561 on) and a u16 in
Layout 1. `itemtradeoffset.dbss` points at each key, so reading the keys in
order needs no index. Layouts in docs/file-formats/dbss/itemtrade_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import parse_counted_rows


FILE_NAME = "itemtrade.dbss"
OFFSET_FILE = "itemtradeoffset.dbss"

LAYOUTS = character_key_layouts(2, first_client=1276)


def parse_itemtrade_records(data: bytes) -> list[dict]:
    """Every character key, in file order.

    Raises ValueError when the file is not exactly the count and its keys, in either width.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: parse_counted_rows(data, struct.Struct(f"<{layout.code}"), ("character_id",), FILE_NAME),
    )
