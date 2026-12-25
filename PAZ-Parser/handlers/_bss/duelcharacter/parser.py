"""`duelcharacter.bss`: the Tag Characters (duel character) options, one fixed record.

    u32 item_copy_quest | u32 need_item_for_copy | u32 need_item_for_individual_copy
    | 10 x u32 unknown_0c .. unknown_30 | u32 unknown_38_count
    | unknown_38_count x u8 unknown_38

58 bytes in all with the two `unknown_38` values of clients 3258 to 3537, 59
with the three of client 3561. Layout 1 in docs/file-formats/bss/duelcharacter_bss.md.
"""

from __future__ import annotations

import struct


FILE_NAME = "duelcharacter.bss"

_HEAD = struct.Struct("<14I")
_FIELDS = (
    "item_copy_quest",
    "need_item_for_copy",
    "need_item_for_individual_copy",
    "unknown_0c",
    "unknown_10",
    "unknown_14",
    "unknown_18",
    "unknown_1c",
    "unknown_20",
    "unknown_24",
    "unknown_28",
    "unknown_2c",
    "unknown_30",
    "unknown_38_count",
)


def parse_duelcharacter_records(data: bytes) -> list[dict]:
    """The one record. Raises ValueError when `unknown_38` does not end where the file does."""
    if len(data) < _HEAD.size:
        raise ValueError(f"{FILE_NAME} is {len(data):,} bytes, the fixed fields need {_HEAD.size}")
    head = dict(zip(_FIELDS, _HEAD.unpack_from(data), strict=True))
    size = _HEAD.size + head["unknown_38_count"]
    if len(data) != size:
        raise ValueError(f"{FILE_NAME} is {len(data):,} bytes, the record is {size:,}")
    return [{**head, "unknown_38": list(data[_HEAD.size :])}]
