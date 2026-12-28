"""`elementalmonsterreward.bss`: the ranking rewards of the Black Shrine bosses.

    u32 count | count x record | u32 part2_count | part2_count x record
    record: character_key | u32 rank_tier_count | rank_tier_count x tier
            | u64 base_reward_count | base_reward_count x reward item
    tier: u32 rank | u64 reward_count | reward_count x reward item
    reward item: u32 item_key | 4 bytes padding | i64 count

No PABR magic. The second table is the one the window reads with its Part 2
(Hwanghae party) flag on. `character_key` is a u32 in Layout 4 (client 3561 on)
and a u16 in the older ones. Layouts 1 and 2 (up to client 3464) store exactly one
item per tier and one base item, without a count before them:

    reward item: u32 item_key | u16 count

Layout 1 ends after the first table. Full layouts in
docs/file-formats/bss/elementalmonsterreward_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from typing import NamedTuple

from _bss.elementalmonsterstat.parser import read_reward_items
from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.record_reader import RecordReader


FILE_NAME = "elementalmonsterreward.bss"

_COUNT = struct.Struct("<I")
_RANK = struct.Struct("<I")
_ITEM_COUNT = struct.Struct("<Q")
_SINGLE_ITEM = struct.Struct("<IH")
_WIDE_HEAD = struct.Struct("<II")
_NARROW_HEAD = struct.Struct("<HI")


@dataclass(frozen=True)
class RewardLayout:
    """One documented layout. `number` is its Layout N in the doc."""

    number: int
    # character_key and rank_tier_count.
    head: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    # Counted reward lists, or one item per list.
    has_reward_counts: bool = True
    has_part2_table: bool = True


# Newest first.
LAYOUTS = (
    RewardLayout(4, _WIDE_HEAD, (ClientRange(WIDE_KEY_CLIENT),)),
    RewardLayout(3, _NARROW_HEAD, (ClientRange(3473, LAST_NARROW_KEY_CLIENT),)),
    RewardLayout(2, _NARROW_HEAD, (ClientRange(2619, 3464),), has_reward_counts=False),
    RewardLayout(1, _NARROW_HEAD, (ClientRange(2224, 2612),), has_reward_counts=False, has_part2_table=False),
)


class RewardTables(NamedTuple):
    records: list[dict]
    # Empty in Layout 1, which has no second table.
    part2_records: list[dict]


def _read_rewards(reader: RecordReader, layout: RewardLayout) -> list[dict]:
    """A counted list of items, or the one item of Layouts 1 and 2, whose item key 0 is an empty list."""
    if layout.has_reward_counts:
        (count,) = reader.unpack(_ITEM_COUNT)
        return read_reward_items(reader, count)
    item_key, item_count = reader.unpack(_SINGLE_ITEM)
    return [{"item_key": item_key, "count": item_count}] if item_key else []


def _read_tier(reader: RecordReader, layout: RewardLayout) -> dict:
    (rank,) = reader.unpack(_RANK)
    rewards = _read_rewards(reader, layout)
    return {"rank": rank, "reward_count": len(rewards), "rewards": rewards}


def _read_record(reader: RecordReader, layout: RewardLayout) -> dict:
    character_key, rank_tier_count = reader.unpack(layout.head)
    rank_tiers = [_read_tier(reader, layout) for _ in range(rank_tier_count)]
    base_rewards = _read_rewards(reader, layout)
    return {
        "character_key": character_key,
        "rank_tier_count": rank_tier_count,
        "rank_tiers": rank_tiers,
        "base_reward_count": len(base_rewards),
        "base_rewards": base_rewards,
    }


def _read_table(reader: RecordReader, layout: RewardLayout) -> list[dict]:
    (count,) = reader.unpack(_COUNT)
    return [_read_record(reader, layout) for _ in range(count)]


def parse_elementalmonsterreward(data: bytes) -> RewardTables:
    """Both tables in file order, read with the first layout, in client order,
    whose last table ends at the end of the file.

    Raises ValueError when no layout fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_tables(data, layout))


def _read_tables(data: bytes, layout: RewardLayout) -> RewardTables:
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    records = _read_table(reader, layout)
    tables = RewardTables(records, _read_table(reader, layout) if layout.has_part2_table else [])
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME}: {reader.remaining():,} bytes left after the last table")
    return tables
