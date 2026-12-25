"""`npcpersonality.dbss` and its index `npcpersonalityoffset.dbss`.

    u32 count | count x (personality_id | 3 x (u16 group_id, u16 need_count)
                         | personality_id_dup | f32 interest_min, interest_max,
                         favor_min, favor_max | u16 personality_type)
    offset: u32 count | count x (personality_id | u32 data_offset | u16 data_size | u16)

`personality_id` is the NPC's character ID: a u32 in Layout 2 (client 3561 on)
and a u16 in Layout 1. Layouts in docs/file-formats/dbss/npcpersonality_dbss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import counted_row_values
from .model import NpcPersonalityOffsetRecord, NpcPersonalityRecord

FILE_NAME = "npcpersonality.dbss"
OFFSET_FILE_NAME = "npcpersonalityoffset.dbss"

LAYOUTS = character_key_layouts(2, first_client=1346)


def parse_npcpersonality_records(data: bytes) -> list[NpcPersonalityRecord]:
    """Every record in file order. Raises ValueError when the file size fits neither layout."""
    rows = parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: counted_row_values(data, struct.Struct(f"<{layout.code}6H{layout.code}4fH"), FILE_NAME),
    )
    return [_personality(index, *values) for index, values in enumerate(rows)]


def _personality(
    row: int,
    personality_id: int,
    group_a_id: int,
    group_a_need_count: int,
    group_b_id: int,
    group_b_need_count: int,
    group_c_id: int,
    group_c_need_count: int,
    _personality_id_dup: int,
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
    """Every index row in file order. Raises ValueError when the file size fits neither layout."""
    rows = parse_with_layouts(
        LAYOUTS,
        OFFSET_FILE_NAME,
        lambda layout: counted_row_values(data, struct.Struct(f"<{layout.code}IHH"), OFFSET_FILE_NAME),
    )
    return [
        NpcPersonalityOffsetRecord(row=index, personality_id=personality_id, data_offset=data_offset, data_size=data_size)
        for index, (personality_id, data_offset, data_size, _unknown_08) in enumerate(rows)
    ]
