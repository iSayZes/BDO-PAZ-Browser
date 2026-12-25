"""`moonblessingss.dbss`: the Moon's Blessing Pearl spending events.

    u32 count | count x row
    row: u16 key | u64 start_time | u64 end_time | u64 max_used_pearl
         | u16 unknown_1a | str16 description_kr | u8 unknown_description_kr_00
         | u32 level_count | level_count x level
    level: str16 title_kr | u32 reward_count | reward_count x reward entry
           | u16 level_no | u64 target_used_pearl

A reward entry is the quest reward entry of `quest.dbss`
(`_common/quest/reward_entry.py`): 180 bytes in Layout 2 (client 3561 on), 178
bytes in Layout 1. Layouts in
docs/file-formats/dbss/moonblessingss_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.quest.reward_entry import (
    REWARD_ENTRY_180,
    REWARD_ENTRY_LAYOUT_2,
    RewardEntryLayout,
    read_reward_entry,
)
from _common.record_reader import RecordReader


FILE_NAME = "moonblessingss.dbss"
KEY_FIELD = "key"

_HEAD = struct.Struct("<HQQQH")
_HEAD_FIELDS = (KEY_FIELD, "start_time", "end_time", "max_used_pearl", "unknown_1a")
_AFTER_DESCRIPTION = struct.Struct("<BI")
_COUNT = struct.Struct("<I")
_LEVEL_TAIL = struct.Struct("<HQ")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    reward_entry: RewardEntryLayout
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    RowLayout(2, REWARD_ENTRY_180, (ClientRange(3561),)),
    RowLayout(1, REWARD_ENTRY_LAYOUT_2, (ClientRange(2923, 3537),)),
)


def _read_level(reader: RecordReader, reward_entry: RewardEntryLayout) -> dict:
    title_kr = reader.text(wide=True)
    (reward_count,) = reader.unpack(_COUNT)
    if reward_count * reward_entry.size > reader.remaining():
        raise ValueError(f"{FILE_NAME} reward count {reward_count:,} runs past the file")
    base_rewards = [read_reward_entry(reader, reward_entry) for _ in range(reward_count)]
    level_no, target_used_pearl = reader.unpack(_LEVEL_TAIL)
    return {
        "title_kr": title_kr,
        "base_rewards": base_rewards,
        "level_no": level_no,
        "target_used_pearl": target_used_pearl,
    }


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    head = dict(zip(_HEAD_FIELDS, reader.unpack(_HEAD), strict=True))
    description_kr = reader.text(wide=True)
    unknown_description_kr_00, level_count = reader.unpack(_AFTER_DESCRIPTION)
    return {
        **head,
        "description_kr": description_kr,
        "unknown_description_kr_00": unknown_description_kr_00,
        "levels": [_read_level(reader, layout.reward_entry) for _ in range(level_count)],
    }


def parse_moonblessingss_rows(data: bytes) -> list[dict]:
    """Every row in file order with its levels, read with the first
    layout, in client order, that fits.

    Raises ValueError when under both layouts a row runs past the file or the
    rows end early.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )


def parse_moonblessingss_records(data: bytes) -> list[dict]:
    """One record per level, in file order, with its row's fields.

    A row without levels has no record. Raises ValueError like
    `parse_moonblessingss_rows`.
    """
    records: list[dict] = []
    for row in parse_moonblessingss_rows(data):
        head = {field: value for field, value in row.items() if field != "levels"}
        records += [{**head, **level} for level in row["levels"]]
    return records
