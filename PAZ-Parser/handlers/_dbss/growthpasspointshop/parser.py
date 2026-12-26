"""`growthpasspointshop.dbss`: the Growth Pass point shop table.

    u32 count | count x 28-byte record
    record: u32 key | u32 key_dup | u32 item_key | u32 item_count | u32 unknown_10
            | u32 item_price | u32 family_purchase_count_limit

Clients 1717 to 3412 hold 15 records (Layout 1), client 3418 and later ship
the count `0` and no records. `growthpasspointshopoffset.dbss` holds bare u32-keyed index rows
that point just past each record's key. Layout in
docs/file-formats/dbss/growthpasspointshop_dbss.md.
"""

from __future__ import annotations

import struct

from _common.binary import u32


FILE_NAME = "growthpasspointshop.dbss"
OFFSET_FILE = "growthpasspointshopoffset.dbss"

COUNT_SIZE = 4
RECORD = struct.Struct("<7I")
_FIELDS = (
    "key", "key_dup", "item_key", "item_count", "unknown_10", "item_price", "family_purchase_count_limit",
)


def parse_growthpasspointshop_records(data: bytes) -> list[dict]:
    """Every record in file order; none for the empty table of the live client.

    Raises ValueError when the file is not exactly its count and that many records.
    """
    if len(data) < COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its record count")
    count = u32(data, 0)
    expected = COUNT_SIZE + count * RECORD.size
    if len(data) != expected:
        raise ValueError(f"{FILE_NAME} declares {count:,} records ({expected:,} bytes) but holds {len(data):,} bytes")
    return [dict(zip(_FIELDS, values)) for values in RECORD.iter_unpack(data[COUNT_SIZE:])]
