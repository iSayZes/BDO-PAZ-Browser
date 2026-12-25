"""`remotequestlist.bss`: the quests the remote quest list can open (client 3561 on).

    PABR | u32 quest_count | quest_count x u32 packed_quest_id
         | empty string table | u32 table_start | u32 0

Full layout in docs/file-formats/bss/remotequestlist_bss.md.
"""

from __future__ import annotations

from _common.pabr_strings import u32_rows
from _common.quest.quest import split_packed_quest_id


FILE_NAME = "remotequestlist.bss"


def parse_remotequestlist(data: bytes) -> list[dict]:
    """Every quest in file order. Raises ValueError when the rows do not fill the file."""
    records = []
    for packed_quest_id in u32_rows(data, FILE_NAME):
        quest_chain_id, quest_id = split_packed_quest_id(packed_quest_id)
        records.append({"quest_chain_id": quest_chain_id, "quest_id": quest_id, "packed_quest_id": packed_quest_id})
    return records
