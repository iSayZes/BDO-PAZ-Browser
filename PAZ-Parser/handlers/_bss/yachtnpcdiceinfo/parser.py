"""`yachtnpcdiceinfo.bss`: the NPC opponents of the Yacht Dice minigame.

    PABR | u32 count | count x row | string table | u32 string_table_start | u32 0

    row: u32 npc_dice_info_key | u16 npc_key | u32 dice_preset_key
         | u64 hand_rank_count | hand_rank_count x u32 hand_rank_key
         | u32 knowledge_key | u8 deck_limit | u8 roll_count_max

The string table is empty. Layout in docs/file-formats/bss/yachtnpcdiceinfo_bss.md.
"""

from __future__ import annotations

import struct

from _common.binary import u32
from _common.counted_rows import read_counted_values
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start
from _common.record_reader import RecordReader


FILE_NAME = "yachtnpcdiceinfo.bss"
KEY_FIELD = "npc_dice_info_key"

_KEY = struct.Struct("<I")
# u16 npc_key | u32 dice_preset_key
_OPPONENT = struct.Struct("<HI")
_LIST_COUNT = struct.Struct("<Q")
_LIST_KEY = struct.Struct("<I")
# u32 knowledge_key | u8 deck_limit | u8 roll_count_max
_ROW_TAIL = struct.Struct("<IBB")


def read_opponent(reader: RecordReader) -> dict:
    """The NPC and its dice preset, the first fields after the row key."""
    npc_key, dice_preset_key = reader.unpack(_OPPONENT)
    return {"npc_key": npc_key, "dice_preset_key": dice_preset_key}


def read_key_list(reader: RecordReader, what: str) -> list[int]:
    """A u64 count and that many u32 keys. Raises ValueError, naming `what`, when they run past the end."""
    return read_counted_values(reader, _LIST_KEY, what, _LIST_COUNT)


def read_game_setup(reader: RecordReader) -> dict:
    """Every field after the row key, which Layout 2 of `yachtnpcdiceinfo.dbss` stores the same way."""
    opponent = read_opponent(reader)
    hand_rank_keys = read_key_list(reader, "hand rank")
    knowledge_key, deck_limit, roll_count_max = reader.unpack(_ROW_TAIL)
    return {
        **opponent,
        "hand_rank_count": len(hand_rank_keys),
        "hand_rank_keys": hand_rank_keys,
        "knowledge_key": knowledge_key,
        "deck_limit": deck_limit,
        "roll_count_max": roll_count_max,
    }


def _read_row(reader: RecordReader) -> dict:
    (key,) = reader.unpack(_KEY)
    return {KEY_FIELD: key, **read_game_setup(reader)}


def parse_yachtnpcdiceinfo_records(data: bytes) -> list[dict]:
    """Every row in file order.

    Raises ValueError on a bad magic, a row that runs past the string table,
    or rows that do not end where the string table starts.
    """
    end = checked_string_table_start(data, FILE_NAME)
    reader = RecordReader(data, HEADER_SIZE, end, FILE_NAME)
    records = [_read_row(reader) for _ in range(u32(data, 4))]
    check_rows_end(data, reader.pos, f"{FILE_NAME} rows")
    return records
