"""`itemcouponreward.dbss` and its offset table: one block of rows per coupon type.

A block is a u32 row count and its rows. No client ships a row, so both files
are only their counts: `itemcouponrewardoffset.dbss` a u32 block count of 4 and
the four row counts, `itemcouponreward.dbss` the same up to client 1341 and the
row counts alone from client 1346 on. Layouts in
docs/file-formats/dbss/itemcouponreward_dbss.md.
"""

from __future__ import annotations

import struct

FILE_NAME = "itemcouponreward.dbss"
OFFSET_FILE = "itemcouponrewardoffset.dbss"

# The coupon types in block order, after the 2016 gc::ECouponType.
COUPON_TYPES = ("territory_supply", "vehicle", "npc_working", "trade")

_WORD = struct.Struct("<I")
_ROW_COUNTS = tuple(f"row_count_{coupon_type}" for coupon_type in COUPON_TYPES)
_COUNTS_WITH_BLOCK_COUNT = ("block_count", *_ROW_COUNTS)


def parse_itemcouponreward_counts(data: bytes, file_name: str) -> list[dict]:
    """Every u32 of the file as a record of its offset, name and value.

    Raises ValueError when a block holds rows, or when the file is not the four
    row counts with or without a block count of 4 in front: no client shows the
    bytes of a row.
    """
    fields = next(
        (names for names in (_ROW_COUNTS, _COUNTS_WITH_BLOCK_COUNT) if len(data) == len(names) * _WORD.size), None
    )
    if fields is None:
        raise ValueError(f"{file_name} is {len(data):,} bytes, not only the counts of {len(COUPON_TYPES)} empty blocks")

    values = [value for (value,) in _WORD.iter_unpack(data)]
    counts = dict(zip(fields, values, strict=True))
    if counts.pop("block_count", len(COUPON_TYPES)) != len(COUPON_TYPES) or any(counts.values()):
        raise ValueError(f"{file_name} holds the counts {values}, not {len(COUPON_TYPES)} empty blocks")
    return [
        {"offset": index * _WORD.size, "field": field, "value": value}
        for index, (field, value) in enumerate(zip(fields, values, strict=True))
    ]
