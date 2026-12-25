"""`yachtnpcdiceinfo.bss`: the NPC opponents of the Yacht Dice minigame.

    PABR | u32 count | count x row | string table | u32 string_table_start | u32 0

    row: u32 npc_dice_info_key | npc_key | u32 dice_preset_key
         | u64 hand_rank_count | hand_rank_count x u32 hand_rank_key
         | u32 knowledge_key | u8 deck_limit | u8 roll_count_max

The string table is empty. `npc_key` is a u32 in Layout 2 (client 3561 on) and
a u16 in Layout 1. Layouts in docs/file-formats/bss/yachtnpcdiceinfo_bss.md.
"""

from __future__ import annotations

import struct

from _common.character_key import character_key_layouts
from _common.client_versions import parse_with_layouts
from _common.counted_rows import read_counted_values
from _common.pabr_strings import read_pabr_records
from _common.record_reader import RecordReader


FILE_NAME = "yachtnpcdiceinfo.bss"
KEY_FIELD = "npc_dice_info_key"

LAYOUTS = character_key_layouts(2, first_client=1790)

_KEY = struct.Struct("<I")
# npc_key | u32 dice_preset_key, with the u16 NPC key of Layout 1.
NARROW_OPPONENT = struct.Struct("<HI")
_LIST_COUNT = struct.Struct("<Q")
_LIST_KEY = struct.Struct("<I")
# u32 knowledge_key | u8 deck_limit | u8 roll_count_max
_ROW_TAIL = struct.Struct("<IBB")


def read_opponent(reader: RecordReader, opponent: struct.Struct) -> dict:
    """The NPC and its dice preset, the first fields after the row key."""
    npc_key, dice_preset_key = reader.unpack(opponent)
    return {"npc_key": npc_key, "dice_preset_key": dice_preset_key}


def read_key_list(reader: RecordReader, what: str) -> list[int]:
    """A u64 count and that many u32 keys. Raises ValueError, naming `what`, when they run past the end."""
    return read_counted_values(reader, _LIST_KEY, what, _LIST_COUNT)


def read_game_setup(reader: RecordReader, opponent: struct.Struct) -> dict:
    """Every field after the row key, which Layout 2 of `yachtnpcdiceinfo.dbss` stores the same way.

    `opponent` unpacks the first two, the NPC key and the dice preset.
    """
    opponent_fields = read_opponent(reader, opponent)
    hand_rank_keys = read_key_list(reader, "hand rank")
    knowledge_key, deck_limit, roll_count_max = reader.unpack(_ROW_TAIL)
    return {
        **opponent_fields,
        "hand_rank_count": len(hand_rank_keys),
        "hand_rank_keys": hand_rank_keys,
        "knowledge_key": knowledge_key,
        "deck_limit": deck_limit,
        "roll_count_max": roll_count_max,
    }


def _read_rows(data: bytes, opponent: struct.Struct) -> list[dict]:
    def read_row(reader: RecordReader) -> dict:
        (key,) = reader.unpack(_KEY)
        return {KEY_FIELD: key, **read_game_setup(reader, opponent)}

    return read_pabr_records(data, read_row, FILE_NAME)


def parse_yachtnpcdiceinfo_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order,
    whose rows end where the string table starts.

    Raises ValueError on a bad magic or when neither layout fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, struct.Struct(f"<{layout.code}I")))
