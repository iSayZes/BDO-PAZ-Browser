"""`rosewarrewardstaticstatus.bss`: the Rose War reward items, one row without and one with a guild.

    PABR | u32 row_count | row_count x Row | string table
    | u32 table_start | u32 0
    Row: 4 x (u64 count | count x Reward) | u8 is_guild
    Reward (16 bytes): u32 item_id | bytes[4] unknown_04 | u64 count

The four lists are the victory, defeat and liberation rewards and a fourth
list. That is Layout 2 (client 3473 on). Layout 1 has one item per list:

    Row (49 bytes): 4 x u32 item_id | 4 x u64 count | u8 is_guild

Full layouts in docs/file-formats/bss/rosewarrewardstaticstatus_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, checked_string_table_start, check_rows_end
from _common.record_reader import RecordReader
from _common.reward_items import read_reward_items, reward_list_of


FILE_NAME = "rosewarrewardstaticstatus.bss"
# The reward lists of a row, in file order; the doc's field names.
REWARD_LISTS: tuple[str, ...] = ("win_rewards", "lose_rewards", "draw_rewards", "unknown_rewards")

_ROW_COUNT = struct.Struct("<I")
_IS_GUILD = struct.Struct("<B")
# Layout 1: the item IDs of the four lists, then their counts.
_SINGLE_ITEMS = struct.Struct("<4I4Q")


def _read_counted_lists(reader: RecordReader) -> list[list[dict]]:
    return [read_reward_items(reader, FILE_NAME) for _ in REWARD_LISTS]


def _read_single_items(reader: RecordReader) -> list[list[dict]]:
    values = reader.unpack(_SINGLE_ITEMS)
    item_ids, counts = values[: len(REWARD_LISTS)], values[len(REWARD_LISTS) :]
    return [reward_list_of(item_id, count) for item_id, count in zip(item_ids, counts, strict=True)]


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # Reads the four reward lists of a row, in `REWARD_LISTS` order.
    read_lists: Callable[[RecordReader], list[list[dict]]]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    RowLayout(2, _read_counted_lists, (ClientRange(3473),)),
    RowLayout(1, _read_single_items, (ClientRange(2935, 3464),)),
)


def parse_reward_rows(data: bytes) -> list[dict]:
    """Every row in file order: `is_guild` and the four reward lists.

    Raises ValueError on a bad magic or trailer, or when under no layout the
    rows end where the string table starts.
    """
    end = checked_string_table_start(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_with(data, end, layout))


def _parse_with(data: bytes, end: int, layout: RowLayout) -> list[dict]:
    reader = RecordReader(data, HEADER_SIZE - _ROW_COUNT.size, end, FILE_NAME)
    (row_count,) = reader.unpack(_ROW_COUNT)
    rows: list[dict] = []
    for _ in range(row_count):
        lists = dict(zip(REWARD_LISTS, layout.read_lists(reader), strict=True))
        (is_guild,) = reader.unpack(_IS_GUILD)
        rows.append({**lists, "is_guild": is_guild})
    check_rows_end(data, reader.pos, f"{FILE_NAME} rows")
    return rows


def parse_reward_records(data: bytes) -> list[dict]:
    """One record per reward item: its row's `is_guild`, its list and the item.

    Raises ValueError like `parse_reward_rows`.
    """
    return [
        {"is_guild": row["is_guild"], "reward_list": name, **reward}
        for row in parse_reward_rows(data)
        for name in REWARD_LISTS
        for reward in row[name]
    ]
