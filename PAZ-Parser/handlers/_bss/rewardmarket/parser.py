"""`rewardmarket.bss`: the pet exchange, the items a pet trades for.

    PABR | u32 row_count | row_count x row | string table | u32 table_start | u32 0
    row: u16 trade_key | u32 pet_key | bytes unknown_06 | u32 reward_count
         | reward_count x (u32 item_key, u64 item_count)

`pet_key` is a `pet.dbss` pet ID. `unknown_06` is 13 bytes in Layout 2 (client
3561 on) and 11 in Layout 1, 0 on every row of both. Layouts in
docs/file-formats/bss/rewardmarket_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_structs
from _common.pabr_strings import HEADER_SIZE, checked_string_table_start
from _common.record_reader import RecordReader


FILE_NAME = "rewardmarket.bss"
KEY_FIELD = "trade_key"

_REWARD = struct.Struct("<IQ")
_REWARD_FIELDS = ("item_key", "item_count")
_COUNT_SIZE = 4


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # trade_key, pet_key, unknown_06
    head: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3561 added two bytes in unknown_06.
LAYOUTS = (
    RowLayout(2, struct.Struct("<HI13s"), (ClientRange(WIDE_KEY_CLIENT),)),
    RowLayout(1, struct.Struct("<HI11s"), (ClientRange(2844, LAST_NARROW_KEY_CLIENT),)),
)


def _read_row(reader: RecordReader, head: struct.Struct) -> dict:
    trade_key, pet_key, unknown_06 = reader.unpack(head)
    rewards = read_counted_structs(reader, _REWARD, _REWARD_FIELDS, f"{FILE_NAME} trade {trade_key} rewards")
    return {
        KEY_FIELD: trade_key,
        "pet_key": pet_key,
        "unknown_06": unknown_06.hex(),
        "reward_count": len(rewards),
        "rewards": rewards,
    }


def parse_rewardmarket_records(data: bytes) -> list[dict]:
    """Every trade in file order.

    Raises ValueError on a bad PABR magic or trailer, or when in neither layout
    the rows end where the string table starts.
    """
    end = checked_string_table_start(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, end, layout.head))


def _read_rows(data: bytes, end: int, head: struct.Struct) -> list[dict]:
    reader = RecordReader(data, HEADER_SIZE, end, FILE_NAME)
    records = [_read_row(reader, head) for _ in range(u32(data, HEADER_SIZE - _COUNT_SIZE))]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} rows end at 0x{reader.pos:X}, the string table starts at 0x{end:X}")
    return records
