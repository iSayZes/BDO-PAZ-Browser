"""`attendance.dbss`: the daily login reward (attendance) events.

    u32 count | count x row
    row: u16 attendance_key | str16 title_kr | i64 time_zone
         | str16 start_date | str16 unknown_start_date_00
         | str16 attendance_end_date | str16 unknown_attendance_end_date_00
         | str16 reward_end_date | str16 unknown_reward_end_date_00
         | str16 event_period_kr | str16 event_expired_kr
         | str16 accept_condition | u8 user_connection_type
         | u32 reward_count | reward_count x Reward
         | u32 overlap_count | i64 overlap_waiting_time
         | u8[7] day_of_week | u32 display_order | u32 text_no
         | u32 guild_level_count | u16[guild_level_count] guild_level
    Reward: u32 day | u32 item_id | u64 item_count | u8 grade_type | str16 desc_kr

That is Layout 3 (client 2235 on). Layout 2 (clients 1749 to 2229) rows end
after `text_no`, with no guild levels. Layout 1 (clients 1250 to
1743) also has no `desc_kr` in a Reward. Nothing in the file names its
layout, so it is read with the first layout, in client order, whose rows end
at the last byte. A field an older layout lacks reads as empty: `desc_kr` ""
and `guild_level` [].

`attendanceoffset.dbss` (u32 count, then u16 key, u32 offset and u32 size per
row, no PABR magic) points at the row start. Layouts in
docs/file-formats/dbss/attendance_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "attendance.dbss"
OFFSET_FILE = "attendanceoffset.dbss"
KEY_FIELD = "attendance_key"
DAYS_PER_WEEK = 7

_KEY = struct.Struct("<H")
_TIME_ZONE = struct.Struct("<q")
_U8 = struct.Struct("<B")
_U32 = struct.Struct("<I")
_REWARD_HEAD = struct.Struct("<IIQB")
# overlap_count, overlap_waiting_time
_OVERLAP = struct.Struct("<Iq")
_DAY_OF_WEEK = struct.Struct(f"<{DAYS_PER_WEEK}B")
# display_order, text_no
_DISPLAY_ORDER = struct.Struct("<II")
_GUILD_LEVEL = struct.Struct("<H")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    has_reward_desc: bool
    has_guild_levels: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 1749 added the reward description, client 2235 the guild levels.
LAYOUTS = (
    RowLayout(3, has_reward_desc=True, has_guild_levels=True, clients=(ClientRange(2235),)),
    RowLayout(2, has_reward_desc=True, has_guild_levels=False, clients=(ClientRange(1749, 2229),)),
    RowLayout(1, has_reward_desc=False, has_guild_levels=False, clients=(ClientRange(1250, 1743),)),
)


def _read_reward(reader: RecordReader, layout: RowLayout) -> dict:
    day, item_id, item_count, grade_type = reader.unpack(_REWARD_HEAD)
    return {
        "day": day,
        "item_id": item_id,
        "item_count": item_count,
        "grade_type": grade_type,
        "desc_kr": reader.text(wide=True) if layout.has_reward_desc else "",
    }


def _read_counted(reader: RecordReader, what: str, item_size: int) -> int:
    (count,) = reader.unpack(_U32)
    if count * item_size > reader.remaining():
        raise ValueError(f"{FILE_NAME} {what} count {count:,} at 0x{reader.pos - _U32.size:X} runs past the file")
    return count


def _read_guild_levels(reader: RecordReader) -> list[int]:
    guild_level_count = _read_counted(reader, "guild level", _GUILD_LEVEL.size)
    return list(reader.unpack(struct.Struct(f"<{guild_level_count}H")))


def _read_row(reader: RecordReader, layout: RowLayout) -> dict:
    (attendance_key,) = reader.unpack(_KEY)
    title_kr = reader.text(wide=True)
    (time_zone,) = reader.unpack(_TIME_ZONE)
    start_date = reader.text(wide=True)
    unknown_start_date_00 = reader.text(wide=True)
    attendance_end_date = reader.text(wide=True)
    unknown_attendance_end_date_00 = reader.text(wide=True)
    reward_end_date = reader.text(wide=True)
    unknown_reward_end_date_00 = reader.text(wide=True)
    event_period_kr = reader.text(wide=True)
    event_expired_kr = reader.text(wide=True)
    accept_condition = reader.text(wide=True)
    (user_connection_type,) = reader.unpack(_U8)
    reward_count = _read_counted(reader, "reward", _REWARD_HEAD.size)
    rewards = [_read_reward(reader, layout) for _ in range(reward_count)]
    overlap_count, overlap_waiting_time = reader.unpack(_OVERLAP)
    day_of_week = list(reader.unpack(_DAY_OF_WEEK))
    display_order, text_no = reader.unpack(_DISPLAY_ORDER)
    guild_level = _read_guild_levels(reader) if layout.has_guild_levels else []
    return {
        KEY_FIELD: attendance_key,
        "title_kr": title_kr,
        "time_zone": time_zone,
        "start_date": start_date,
        "unknown_start_date_00": unknown_start_date_00,
        "attendance_end_date": attendance_end_date,
        "unknown_attendance_end_date_00": unknown_attendance_end_date_00,
        "reward_end_date": reward_end_date,
        "unknown_reward_end_date_00": unknown_reward_end_date_00,
        "event_period_kr": event_period_kr,
        "event_expired_kr": event_expired_kr,
        "accept_condition": accept_condition,
        "user_connection_type": user_connection_type,
        "rewards": rewards,
        "overlap_count": overlap_count,
        "overlap_waiting_time": overlap_waiting_time,
        "day_of_week": day_of_week,
        "display_order": display_order,
        "text_no": text_no,
        "guild_level": guild_level,
    }


def parse_attendance_records(data: bytes) -> list[dict]:
    """Every attendance event in file order, read with the first layout (in
    client order) whose rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )


def parse_attendanceoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row: attendance key, row offset and row size. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
