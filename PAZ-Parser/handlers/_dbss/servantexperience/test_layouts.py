"""Both documented Level Record layouts read back from a one-record built file."""

from __future__ import annotations

import struct

import pytest

from .parser import parse_servantexperience_records

_CHARACTER = 9989
_LEVEL = 3
_DICE = "1D13"
_STATS = (1_375_000, 1_375_000, 1_225_000, 1_225_000, 0, 0, 0, 0)
# Zero bytes before unknown_2a, before the max lucks, before max_varied_speed
# and before stats, per layout (the doc's Level Record).
_GAPS = {3: (20, 20, 24, 12), 2: (20, 20, 16, 12), 1: (20, 20, 28, 8)}
# Zero bytes between max_varied_speed and unknown_7a.
_GAP_AFTER_VARIED_SPEED = {3: 8, 2: 0, 1: 0}
_STUN_GAUGE = 100
_UNKNOWN_OLD_11A = 1_000_000
_RECORD_START = 4


def _text(value: str) -> bytes:
    return struct.pack("<Q", len(value)) + value.encode("utf-16-le")


def _record(layout: int) -> bytes:
    to_2a, to_42, to_6e, to_8a = _GAPS[layout]
    is_layout_1 = layout == 1
    head = struct.pack("<IiQfI" if layout == 3 else "<HiQfI", _CHARACTER, _LEVEL, 5000, 1630.0, 3400)
    stun = struct.pack("<h", _STUN_GAUGE) if is_layout_1 else b""
    body = (
        bytes(to_2a) + struct.pack("<f", 0.0)
        + bytes(to_42) + struct.pack("<4Iqf", 5, 5, 5, 5, 1_800_000, 1.0)
        + bytes(to_6e) + struct.pack("<3I", 10, 10, 10)
        + bytes(_GAP_AFTER_VARIED_SPEED[layout]) + struct.pack("<f", 0.0)
        + bytes(to_8a) + struct.pack("<8I", *_STATS)
    )
    body_strings = (_text("1D1") + struct.pack("<I", 0)) * 3
    old_u32 = struct.pack("<I", _UNKNOWN_OLD_11A) if is_layout_1 else b""
    dice = _text(_DICE) * 6
    return head + stun + body + body_strings + bytes(48) + old_u32 + dice + bytes(32)


def _files(record: bytes, layout: int) -> tuple[bytes, bytes]:
    """A data file holding `record` and its one-row offset file."""
    index_row = "<4I" if layout == 3 else "<HHII"
    offset_data = struct.pack("<I", 1) + struct.pack(index_row, _CHARACTER, _LEVEL, _RECORD_START, len(record))
    return struct.pack("<I", 1) + record, offset_data


@pytest.mark.parametrize("layout", [3, 2, 1])
def test_each_layout_reads_its_record(layout: int) -> None:
    """Layout 1 records add unknown_old_16 and unknown_old_11a and keep the Layout 2 names."""
    (record,) = parse_servantexperience_records(*_files(_record(layout), layout))

    assert (record["character_id"], record["level"], record["exp"]) == (_CHARACTER, _LEVEL, 5000)
    assert (record["max_hp"], record["max_mp"], record["max_weight"]) == (1630, 3400, 1_800_000)
    assert (record["acceleration"], record["turn"], record["cannon_stats"]) == (1_375_000, 1_225_000, [0, 0, 0, 0])
    assert record["max_varied_speed"] == [10, 10, 10]
    assert record["growth_dice"] == [_DICE] * 6
    assert record.get("unknown_old_16") == (_STUN_GAUGE if layout == 1 else None)
    assert record.get("unknown_old_11a") == (_UNKNOWN_OLD_11A if layout == 1 else None)


@pytest.mark.parametrize("layout", [3, 2])
def test_a_record_of_no_layout_raises(layout: int) -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_servantexperience_records(*_files(_record(layout) + bytes(2), layout))
