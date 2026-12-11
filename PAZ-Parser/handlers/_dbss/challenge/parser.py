"""`challenge.dbss`: the challenges of the character window, keyed by challenge key.

    u32 count | count x (u16 key_prefix | row)
    row: u16 challenge_key | u32 challenge_type | str16 title_kr
         | str16 description_kr | str16 progress_condition | str16 reward_condition
         | u32 complete_condition_type | i32 condition_param1 | i32 condition_param2
         | u32 reset_type | i32 reset_value
         | u32 base_reward_count | 178-byte reward entries
         | u32 select_reward_count | 178-byte reward entries
         | u32 unknown_select_rewards_00 | i64 unknown_select_rewards_04
         | u8 is_reward_overlapable | u8 is_save_repository | u32 optional_type
         | u8 unknown_select_rewards_12 | u8 is_show_icon | u32 unknown_select_rewards_14

`key_prefix` repeats `challenge_key`. `challengeoffset.dbss` (u32 count, then
u16 key, u32 offset and u32 size per row, no PABR magic) points past the key
prefix. The reward entries are read by `_common/quest/reward_entry.py`.

That is Layout 2 (client 2923 on). Layout 1 (clients 1598 to 2250) has
188-byte reward entries and an i64 `expected_price` between
`is_save_repository` and `optional_type`. Nothing in the file names its
layout, so it is read with the first layout, in client order, whose rows end
at the last byte (`LAYOUTS`). Both layouts in
docs/file-formats/dbss/challenge_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.quest.reward_entry import (
    REWARD_ENTRY_LAYOUT_1,
    REWARD_ENTRY_LAYOUT_2,
    RewardEntryLayout,
    read_reward_list,
)
from _common.record_reader import RecordReader


FILE_NAME = "challenge.dbss"
OFFSET_FILE = "challengeoffset.dbss"
KEY_FIELD = "challenge_key"

_HEAD = struct.Struct("<HHI")
# complete_condition_type, condition_param1, condition_param2, reset_type, reset_value
_CONDITION = struct.Struct("<IiiIi")
_TAIL_FIELDS_LAYOUT_2 = (
    "unknown_select_rewards_00",
    "unknown_select_rewards_04",
    "is_reward_overlapable",
    "is_save_repository",
    "optional_type",
    "unknown_select_rewards_12",
    "is_show_icon",
    "unknown_select_rewards_14",
)
# Layout 1 adds expected_price after is_save_repository.
_TAIL_FIELDS_LAYOUT_1 = (*_TAIL_FIELDS_LAYOUT_2[:4], "expected_price", *_TAIL_FIELDS_LAYOUT_2[4:])


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc.

    `tail` unpacks the fields after the select rewards, named by `tail_fields`.
    """

    number: int
    reward_entry: RewardEntryLayout
    tail: struct.Struct
    tail_fields: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    RowLayout(
        2, REWARD_ENTRY_LAYOUT_2, struct.Struct("<IqBBIBBI"), _TAIL_FIELDS_LAYOUT_2, clients=(ClientRange(2923),)
    ),
    RowLayout(
        1,
        REWARD_ENTRY_LAYOUT_1,
        struct.Struct("<IqBBqIBBI"),
        _TAIL_FIELDS_LAYOUT_1,
        clients=(ClientRange(1598, 2250),),
    ),
)


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    key_prefix, challenge_key, challenge_type = reader.unpack(_HEAD)
    if key_prefix != challenge_key:
        raise ValueError(f"{FILE_NAME} row {challenge_key} follows the key prefix {key_prefix}")
    title_kr = reader.text(wide=True)
    description_kr = reader.text(wide=True)
    progress_condition = reader.text(wide=True)
    reward_condition = reader.text(wide=True)
    (
        complete_condition_type,
        condition_param1,
        condition_param2,
        reset_type,
        reset_value,
    ) = reader.unpack(_CONDITION)
    base_rewards = read_reward_list(reader, layout.reward_entry)
    select_rewards = read_reward_list(reader, layout.reward_entry)
    tail = dict(zip(layout.tail_fields, reader.unpack(layout.tail), strict=True))
    return {
        KEY_FIELD: challenge_key,
        "challenge_type": challenge_type,
        "title_kr": title_kr,
        "description_kr": description_kr,
        "progress_condition": progress_condition,
        "reward_condition": reward_condition,
        "complete_condition_type": complete_condition_type,
        "condition_param1": condition_param1,
        "condition_param2": condition_param2,
        "reset_type": reset_type,
        "reset_value": reset_value,
        "base_reward_count": len(base_rewards),
        "base_rewards": base_rewards,
        "select_reward_count": len(select_rewards),
        "select_rewards": select_rewards,
        **tail,
    }


def parse_challenge_records(data: bytes) -> list[dict]:
    """Every challenge row in file order, read with the first layout (in
    client order) whose rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when in every layout a
    row runs past the file, its key prefix differs from its key, or the rows
    end before the last byte.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )


def parse_challengeoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row: challenge key, row offset and row size. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
