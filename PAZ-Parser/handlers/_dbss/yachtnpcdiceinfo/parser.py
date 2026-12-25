"""`yachtnpcdiceinfo.dbss`: the NPC opponents of the Yacht Dice minigame, up to client 1784.

    u32 count | count x (u32 npc_dice_info_key | u32 npc_dice_info_key_dup | game setup)
    game setup: u16 npc_key | u32 dice_preset_key
         | u64 hand_rank_count | hand_rank_count x u32 hand_rank_key
         | u32 knowledge_key | u8 deck_limit | u8 roll_count_max

That is Layout 2 (clients 1685 to 1784), the row of `yachtnpcdiceinfo.bss`
with its key stored twice. Client 1790 has the `.bss`. Layout 1 (1614 to
1680) ends a row at `deck_limit`, with no knowledge entry and no roll limit,
and its list holds other keys than the hand ranks.
`yachtnpcdiceinfooffset.dbss` points at the second copy of the key. Full
layouts in docs/file-formats/dbss/yachtnpcdiceinfo_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _bss.yachtnpcdiceinfo.parser import KEY_FIELD, NARROW_OPPONENT, read_game_setup, read_key_list, read_opponent
from _common.client_versions import ClientRange, parse_with_layouts
from _common.record_reader import RecordReader
from _dbss.yacht_common.keyed_rows import parse_keyed_rows


FILE_NAME = "yachtnpcdiceinfo.dbss"
OFFSET_FILE = "yachtnpcdiceinfooffset.dbss"

# Layout 1's list, named by its offset in the row.
LIST_COUNT_FIELD = "unknown_0e"
LIST_FIELD = "unknown_16"
_DECK_LIMIT = struct.Struct("<B")


def _read_setup_layout_2(reader: RecordReader) -> dict:
    return {**read_game_setup(reader, NARROW_OPPONENT), LIST_COUNT_FIELD: None, LIST_FIELD: []}


def _read_setup_layout_1(reader: RecordReader) -> dict:
    opponent = read_opponent(reader, NARROW_OPPONENT)
    keys = read_key_list(reader, LIST_FIELD)
    (deck_limit,) = reader.unpack(_DECK_LIMIT)
    return {
        **opponent,
        "hand_rank_count": None,
        "hand_rank_keys": [],
        "knowledge_key": None,
        "deck_limit": deck_limit,
        "roll_count_max": None,
        LIST_COUNT_FIELD: len(keys),
        LIST_FIELD: keys,
    }


@dataclass(frozen=True)
class SetupLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    read_setup: Callable[[RecordReader], dict]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    SetupLayout(2, _read_setup_layout_2, (ClientRange(1685, 1784),)),
    SetupLayout(1, _read_setup_layout_1, (ClientRange(1614, 1680),)),
)


def parse_yachtnpcdiceinfo_dbss_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file.

    A field the layout lacks is None (an empty list for the lists). Raises
    ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: parse_keyed_rows(data, FILE_NAME, KEY_FIELD, layout.read_setup),
    )
