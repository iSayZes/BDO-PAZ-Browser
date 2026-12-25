"""`shadowarenaattendance.bss`: the Shadow Arena attendance event and its daily rewards.

    PABR | u32 reward_group_count | reward groups | u32 option_count | options
    | string table | u32 string_table_start | u32 0

    reward group: u32 reward_count | reward_count x (u16 attendance_key, u8 day,
                  u32 item_key, i64 item_count, u8 grade_type)
    option:       u16 attendance_key | u32 title_ref | u32 event_period_ref
                  | i64 start_date | i64 attendance_end_date

Both refs index the string table. Clients 1774 and later store no reward group.
Layout in docs/file-formats/bss/shadowarenaattendance_bss.md.
"""

from __future__ import annotations

import struct

from _common.counted_rows import read_counted_structs
from _common.pabr_strings import U32_SIZE, checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "shadowarenaattendance.bss"
KEY_FIELD = "attendance_key"

_COUNT = struct.Struct("<I")
_REWARD = struct.Struct("<HBIqB")
_REWARD_FIELDS = (KEY_FIELD, "day", "item_key", "item_count", "grade_type")
_OPTION = struct.Struct("<HIIqq")
_OPTION_FIELDS = (KEY_FIELD, "title_ref", "event_period_ref", "start_date", "attendance_end_date")


def _read_rewards(reader: RecordReader) -> list[dict]:
    """The rewards of every group, in file order."""
    (group_count,) = reader.unpack(_COUNT)
    return [reward for _ in range(group_count) for reward in read_counted_structs(reader, _REWARD, _REWARD_FIELDS, "rewards")]


def _record(option: dict, rewards: list[dict], strings: list[str]) -> dict:
    return {
        **option,
        "title_kr": string_at(strings, option["title_ref"]),
        "event_period_kr": string_at(strings, option["event_period_ref"]),
        "rewards": [reward for reward in rewards if reward[KEY_FIELD] == option[KEY_FIELD]],
    }


def parse_shadowarenaattendance_records(data: bytes) -> list[dict]:
    """Every attendance event with its rewards.

    Raises ValueError on a bad magic or trailer, a list that runs past the
    string table, lists that end before it, or a reward no event has.
    """
    end = checked_string_table_start(data, FILE_NAME)
    reader = RecordReader(data, U32_SIZE, end, FILE_NAME)
    rewards = _read_rewards(reader)
    options = read_counted_structs(reader, _OPTION, _OPTION_FIELDS, "options")
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} options end at 0x{reader.pos:X}, but the string table starts at 0x{end:X}")
    orphans = {reward[KEY_FIELD] for reward in rewards} - {option[KEY_FIELD] for option in options}
    if orphans:
        raise ValueError(f"{FILE_NAME} has rewards for the unknown attendance keys {sorted(orphans)}")
    strings = read_string_table(data)
    return [_record(option, rewards, strings) for option in options]
