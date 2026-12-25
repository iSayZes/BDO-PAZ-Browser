"""`growthpasstotalreward.dbss`: the rewards for the quests completed over the whole Growth Pass.

    PABR | u32 row_count | row_count x Row | empty string table | u32 table_start | u32 0
    Row: u32 total_reward_key | reward group | u32 total_clear_count

The reward group is the one of `quest.dbss` (`_common/quest/reward_entry.py`),
one layout per reward entry size. The file has the PABR container of a `.bss`
and no offset file. Full layout in
docs/file-formats/dbss/growthpasstotalreward_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import read_pabr_records
from _common.quest.reward_entry import (
    REWARD_ENTRY_182,
    REWARD_ENTRY_186,
    REWARD_ENTRY_LAYOUT_1,
    REWARD_ENTRY_LAYOUT_2,
    RewardEntryLayout,
    read_reward_group,
)
from _common.record_reader import RecordReader


FILE_NAME = "growthpasstotalreward.dbss"

_U32 = struct.Struct("<I")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    reward_entry: RewardEntryLayout
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    RowLayout(4, REWARD_ENTRY_LAYOUT_2, (ClientRange(2923, 3412),)),
    RowLayout(3, REWARD_ENTRY_182, (ClientRange(2583, 2919),)),
    RowLayout(2, REWARD_ENTRY_186, (ClientRange(2553, 2575),)),
    RowLayout(1, REWARD_ENTRY_LAYOUT_1, (ClientRange(1717, 2545),)),
)


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    (total_reward_key,) = reader.unpack(_U32)
    rewards = read_reward_group(reader, layout.reward_entry)
    (total_clear_count,) = reader.unpack(_U32)
    return {"total_reward_key": total_reward_key, **rewards, "total_clear_count": total_clear_count}


def parse_growthpasstotalreward_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end at the string table.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_pabr_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )
