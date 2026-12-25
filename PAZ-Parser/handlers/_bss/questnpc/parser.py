"""`acceptquest.bss` and `completequest.bss`: the NPC dialog that gives or takes each quest.

    PABR | u32 count | count x row | u32 0 | u32 rows_end | u32 0

The tail is the PABR string table of `exploration.bss` with no strings. Each
row is npc_id | u16 quest_chain_id | u16 quest_id | u16 dialog_index, with a u16
`npc_id` in Layout 1 and a u32 one in Layout 2 (client 3561 on). The NPC and the
dialog index are a `detail_dialog.dbss` key. Full layout in
docs/file-formats/bss/acceptquest_bss.md and completequest_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from typing import TypedDict

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import fixed_row_offsets


@dataclass(frozen=True)
class QuestNpcLayout:
    """One documented row. `number` is its Layout N in the docs."""

    number: int
    # npc_id | quest_chain_id | quest_id | dialog_index
    row: struct.Struct
    # Test clients this layout reads (the docs' Versions tables, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    QuestNpcLayout(2, struct.Struct("<IHHH"), (ClientRange(3561),)),
    QuestNpcLayout(1, struct.Struct("<HHHH"), (ClientRange(972, 3537),)),
)


class QuestNpcRecord(TypedDict):
    packed_quest_id: int
    quest_chain_id: int
    quest_id: int
    npc_id: int
    dialog_index: int


def parse_quest_npc_records(data: bytes, file_name: str) -> list[QuestNpcRecord]:
    """Every row in file order, raw: `npc_id` 0 means the quest names no NPC.

    Raises ValueError on a bad magic, or when the rows of no layout end where
    the trailer says: then the row size has changed and every field is suspect.
    """
    return parse_with_layouts(LAYOUTS, file_name, lambda layout: _records(data, file_name, layout.row))


def _records(data: bytes, file_name: str, row: struct.Struct) -> list[QuestNpcRecord]:
    records: list[QuestNpcRecord] = []
    for offset in fixed_row_offsets(data, row.size, file_name):
        npc_id, quest_chain_id, quest_id, dialog_index = row.unpack_from(data, offset)
        records.append({
            "packed_quest_id": quest_id << 16 | quest_chain_id,
            "quest_chain_id": quest_chain_id,
            "quest_id": quest_id,
            "npc_id": npc_id,
            "dialog_index": dialog_index,
        })
    return records
