"""`shadowarenaattendance.bss`, read from files built here: the live client does not ship it."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry

from .handler import ShadowArenaAttendanceBssHandler
from .parser import FILE_NAME, parse_shadowarenaattendance_records


_U32 = struct.Struct("<I")
_KEY = 1
_SILVER = 1
# 2020-11-19 00:00 KST and 2020-12-17 23:59 KST.
_START = 1605711600
_END = 1608217140
_REWARD = struct.pack("<HBIqB", _KEY, 1, _SILVER, 1000, 1)
_OPTION = struct.pack("<HIIqq", _KEY, 0, 1, _START, _END)


def _file(rewards: list[bytes], options: list[bytes]) -> bytes:
    groups = _U32.pack(1) + _U32.pack(len(rewards)) + b"".join(rewards) if rewards else _U32.pack(0)
    head = b"PABR" + groups + _U32.pack(len(options)) + b"".join(options)
    table = _U32.pack(2) + b"".join(
        b"\x01" + _U32.pack(len(text) * 2) + text.encode("utf-16-le") for text in ("출석 보상", "2020")
    )
    return head + table + _U32.pack(len(head)) + _U32.pack(0)


def _records(data: bytes) -> list[dict]:
    entry = PazEntry("", f"gamecommondata/binary/{FILE_NAME}", 0, 0, 0, 0, 0)
    return ShadowArenaAttendanceBssHandler().get_records(data, entry, {})


def test_an_event_reads_its_texts_dates_and_rewards() -> None:
    (record,) = _records(_file([_REWARD], [_OPTION]))

    assert (record["attendance_key"], record["title_kr"], record["event_period_kr"]) == (_KEY, "출석 보상", "2020")
    assert (record["start_date"], record["attendance_end_date"]) == (_START, _END)
    assert record["rewards"] == [
        {"attendance_key": _KEY, "day": 1, "item_key": _SILVER, "item_count": 1000, "grade_type": 1}
    ]
    html = ShadowArenaAttendanceBssHandler().render_records_page([record], 0, 1)
    assert "2020-11-18 15:00 UTC" in html and "x1,000" in html


def test_an_event_without_rewards_and_an_empty_file_read() -> None:
    assert _records(_file([], [_OPTION]))[0]["rewards"] == []
    assert _records(_file([], [])) == []


def test_a_reward_of_no_event_raises() -> None:
    with pytest.raises(ValueError, match="unknown attendance keys"):
        parse_shadowarenaattendance_records(_file([_REWARD], []))


def test_a_truncated_file_gives_the_error_record() -> None:
    data = _file([_REWARD], [_OPTION])
    (record,) = _records(data[:20] + data[21:])
    assert FILE_NAME in record["_error"]
