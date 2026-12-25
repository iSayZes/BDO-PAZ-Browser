"""All three documented Row layouts read back from a small built file."""

from __future__ import annotations

import struct

import pytest

from .parser import parse_attendance_records

_GAP = bytes(8)
_ATTENDANCE_KEY = 7
_GUILD_LEVELS = (2, 3, 4)


def _str16(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le")


def _file(layout: int) -> bytes:
    """One event with one reward, in the Row and Reward shape of `layout`."""
    reward = struct.pack("<IIQB", 1, 16001, 3, 0) + (_str16("Note") if layout >= 2 else b"")
    guild_levels = struct.pack(f"<I{len(_GUILD_LEVELS)}H", len(_GUILD_LEVELS), *_GUILD_LEVELS) if layout == 3 else b""
    row = (
        struct.pack("<H", _ATTENDANCE_KEY)
        + (_str16("2026-01-01 00:00") + _GAP) * 4
        + _str16("Period")
        + _str16("Expired") + _GAP
        + struct.pack("<BI", 0, 1)
        + reward
        + struct.pack("<III", 1, 3600, 0)
        + bytes([1, 0, 0, 0, 0, 0, 1])
        + struct.pack("<I4s", 9, bytes(4))
        + guild_levels
    )
    return struct.pack("<I", 1) + row


@pytest.mark.parametrize("layout", [3, 2, 1])
def test_each_layout_reads_the_same_event(layout: int) -> None:
    (record,) = parse_attendance_records(_file(layout))

    assert (record["attendance_key"], record["event_expired_kr"], record["display_order"]) == (
        _ATTENDANCE_KEY, "Expired", 9,
    )
    assert [(r["day"], r["item_id"]) for r in record["rewards"]] == [(1, 16001)]


def test_only_layout_3_has_guild_levels() -> None:
    assert parse_attendance_records(_file(3))[0]["guild_level"] == list(_GUILD_LEVELS)
    assert parse_attendance_records(_file(2))[0]["guild_level"] == []


def test_a_layout_1_reward_has_no_description() -> None:
    assert parse_attendance_records(_file(2))[0]["rewards"][0]["desc_kr"] == "Note"
    assert parse_attendance_records(_file(1))[0]["rewards"][0]["desc_kr"] == ""
