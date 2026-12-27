"""`npcpersonality.dbss` and its index `npcpersonalityoffset.dbss`.

    u32 count | count x (personality_id | 3 x (u16 group_id, u16 need_count)
                         | personality_id_dup | f32 interest_min, interest_max,
                         favor_min, favor_max | u16 personality_type)
    offset: u32 count | count x (personality_id | u32 data_offset | u32 data_size)

`personality_id` is the NPC's character ID: a u32 in Layout 3 (client 3561 on)
and a u16 before. Layout 1 (clients 1286 to 1341) has no `personality_id` at the
start of a record, only the copy. Layouts in docs/file-formats/dbss/npcpersonality_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import KeyLayout, character_key_layouts
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import counted_row_values
from _common.pabr_offset import parse_bare_offset_rows
from .model import NpcPersonalityOffsetRecord, NpcPersonalityRecord

FILE_NAME = "npcpersonality.dbss"

# Newest first. Layout 1 has no key at the start of a record.
_NO_LEADING_KEY = KeyLayout(1, "H", (ClientRange(1286, 1341),))
LAYOUTS = (*character_key_layouts(3, first_client=1346), _NO_LEADING_KEY)


def parse_npcpersonality_records(data: bytes) -> list[NpcPersonalityRecord]:
    """Every record in file order. Raises ValueError when the file size fits no layout."""
    rows = parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: counted_row_values(data, _record_struct(layout), FILE_NAME))
    return [_personality(index, *values) for index, values in enumerate(rows)]


def _record_struct(layout: KeyLayout) -> struct.Struct:
    """A record from `group_a_id` on, with the leading key skipped where the layout has one."""
    leading_key = "" if layout is _NO_LEADING_KEY else f"{struct.calcsize(f'<{layout.code}')}x"
    return struct.Struct(f"<{leading_key}6H{layout.code}4fH")


def _personality(
    row: int,
    group_a_id: int,
    group_a_need_count: int,
    group_b_id: int,
    group_b_need_count: int,
    group_c_id: int,
    group_c_need_count: int,
    personality_id: int,
    interest_min: float,
    interest_max: float,
    favor_min: float,
    favor_max: float,
    personality_type: int,
) -> NpcPersonalityRecord:
    return NpcPersonalityRecord(
        row=row,
        personality_id=personality_id,
        group_a_id=group_a_id,
        group_a_need_count=group_a_need_count,
        group_b_id=group_b_id,
        group_b_need_count=group_b_need_count,
        group_c_id=group_c_id,
        group_c_need_count=group_c_need_count,
        interest_min=interest_min,
        interest_max=interest_max,
        favor_min=favor_min,
        favor_max=favor_max,
        personality_type=personality_type,
    )


def parse_npcpersonalityoffset_records(data: bytes) -> list[NpcPersonalityOffsetRecord]:
    """Every index row in file order. Raises ValueError when the file cannot hold its count."""
    return [
        NpcPersonalityOffsetRecord(row=index, personality_id=row.entry_id, data_offset=row.offset, data_size=row.size)
        for index, row in enumerate(parse_bare_offset_rows(data))
    ]
