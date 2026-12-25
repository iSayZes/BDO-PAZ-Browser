"""`plantworkerselect.bss`: the workers each town offers for hire, with their price.

    u32 group_count | group_count x (u32 entry_count | entry_count x entry)
    entry: u16 selection_id | worker_id | u32 unknown_04 | u32 hire_cost | u32 unknown_0c

No magic and no string table. `worker_id` is a u32 in Layout 2 (client 3561 on)
and a u16 in Layout 1. Layouts in docs/file-formats/bss/plantworkerselect_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.record_reader import RecordReader


FILE_NAME = "plantworkerselect.bss"

LAYOUTS = character_key_layouts(2, first_client=2783)
_COUNT = struct.Struct("<I")


def parse_plantworkerselect_records(data: bytes) -> list[dict]:
    """Every entry of every group in file order, read with the first layout,
    in client order, whose groups end at the last byte of the file.

    Raises ValueError when neither layout does.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_groups(data, struct.Struct(f"<H{layout.code}III")))


def _read_groups(data: bytes, entry: struct.Struct) -> list[dict]:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    records: list[dict] = []
    (group_count,) = reader.unpack(_COUNT)
    for group in range(group_count):
        (entry_count,) = reader.unpack(_COUNT)
        for row in range(entry_count):
            selection_id, worker_id, unknown_04, hire_cost, unknown_0c = reader.unpack(entry)
            records.append({
                "group": group,
                "row": row,
                "entry_count": entry_count,
                "selection_id": selection_id,
                "worker_id": worker_id,
                "unknown_04": unknown_04,
                "hire_cost": hire_cost,
                "unknown_0c": unknown_0c,
            })
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} groups end {reader.remaining()} bytes before the file does")
    return records
