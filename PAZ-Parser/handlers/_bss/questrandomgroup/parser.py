"""`questrandomgroup.bss`: the groups `checkRandomGroup(group, index)` reads.

    PABR | u32 count | count x row | string table | u32 string_table_start | u32 0

    row (32 bytes): u64 unknown_00 | u32 group_key | u8 quest_count
        | u8 unknown_0d | u16 quest_chain_id | u16 draw_count | u16 unknown_12
        | u32 unknown_14 | u16 unknown_18 | bytes[6] unknown_1a

The string table is empty. Layout in docs/file-formats/bss/questrandomgroup_bss.md.
"""

from __future__ import annotations

import struct

from _common.pabr_strings import fixed_row_offsets


FILE_NAME = "questrandomgroup.bss"

ROW = struct.Struct("<QIBBHHHIH6s")


def parse_questrandomgroup_records(data: bytes) -> list[dict]:
    """One record per row, in file order.

    Raises ValueError on a bad magic or rows that do not end where the
    string table starts.
    """
    records: list[dict] = []
    for pos in fixed_row_offsets(data, ROW.size, FILE_NAME):
        (
            unknown_00,
            group_key,
            quest_count,
            unknown_0d,
            quest_chain_id,
            draw_count,
            unknown_12,
            unknown_14,
            unknown_18,
            unknown_1a,
        ) = ROW.unpack_from(data, pos)
        records.append({
            "group_key": group_key,
            "quest_count": quest_count,
            "quest_chain_id": quest_chain_id,
            "draw_count": draw_count,
            "unknown_00": unknown_00,
            "unknown_0d": unknown_0d,
            "unknown_12": unknown_12,
            "unknown_14": unknown_14,
            "unknown_18": unknown_18,
            "unknown_1a": unknown_1a.hex(),
        })
    return records
