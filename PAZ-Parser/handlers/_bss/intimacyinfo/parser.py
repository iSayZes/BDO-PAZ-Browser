"""`intimacyinfo.bss`: what an NPC offers at an amity level (the dialog's amity list).

    PABR | u32 row_count | row_count x row | u32 string_count (0)
    | u32 table_start | u32 0
    row: character_key | u32 info_count | info_count x info
    info: character_key | i32 intimacy | u32 type_index
         | u32 operator_type | u32 knowledge_key
         | u16 quest_group (type 0) or dialog_index (other types) | u16 quest_id
         | u32 unknown_quest_id_02

`character_key` is a u32 in Layout 2 (client 3561 on), which makes an info 28
bytes, and a u16 in Layout 1, 26 bytes. Layouts in
docs/file-formats/bss/intimacyinfo_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start
from _common.record_reader import RecordReader


FILE_NAME = "intimacyinfo.bss"
KEY_FIELD = "character_key"
# eIntimacyInformationTypeInfo_Quest: the u16 after knowledge_key is the quest group;
# on the other types it is the NPC's dialog index.
QUEST_TYPE = 0

LAYOUTS = character_key_layouts(2, first_client=845)


def _info(values: tuple) -> dict:
    character_key, intimacy, type_index, operator_type, knowledge_key, group_or_dialog, quest_id, unknown = values
    info = {
        "character_key": character_key,
        "intimacy": intimacy,
        "type_index": type_index,
        "operator_type": operator_type,
        "knowledge_key": knowledge_key,
    }
    if type_index == QUEST_TYPE:
        info["quest_group"] = group_or_dialog
    else:
        info["dialog_index"] = group_or_dialog
    return {**info, "quest_id": quest_id, "unknown_quest_id_02": unknown}


def parse_intimacyinfo_records(data: bytes) -> list[dict]:
    """One record per NPC, with its amity entries in file order.

    Raises ValueError on a bad magic, or when in neither layout the rows end
    where the string table starts.
    """
    end = checked_string_table_start(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, end, layout.code))


def _read_rows(data: bytes, end: int, key_code: str) -> list[dict]:
    row_head = struct.Struct(f"<{key_code}I")
    info = struct.Struct(f"<{key_code}iIIIHHI")
    reader = RecordReader(data, HEADER_SIZE, end, FILE_NAME)
    records = []
    for _ in range(struct.unpack_from("<I", data, 4)[0]):
        character_key, info_count = reader.unpack(row_head)
        infos = [_info(reader.unpack(info)) for _ in range(info_count)]
        records.append({KEY_FIELD: character_key, "infos": infos})
    check_rows_end(data, reader.pos, f"{FILE_NAME} rows")
    return records
