"""Every documented Level Record layout read back from a one-record built file."""

from __future__ import annotations

import struct

import pytest

from .parser import LAYOUTS, LevelLayout, parse_servantexperience_records

_CHARACTER = 9989
_LEVEL = 3
_DICE = "1D13"
_MOVE_STATS = (1_375_000, 1_375_000, 1_225_000, 1_225_000)
_STUN_GAUGE = 100
_DAMAGE_RATE = 1_000_000
_RECORD_START = 4
_WIDE_KEY_LAYOUT = 6
_FIRST_LAYOUT = 1
# Layouts whose records hold stun_gauge and damage_rate.
_OLD_LAYOUTS = (2, _FIRST_LAYOUT)
# Zero bytes from production_hit to max_varied_speed, from there to
# injury_hp_regen, and from there to the servant stats, per layout.
_GAPS = {6: (24, 8, 12), 5: (16, 0, 12), 4: (16, 0, 8), 3: (28, 0, 8), 2: (28, 0, 8), 1: (28, 0, 8)}
_BY_LAYOUT = pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout {layout.number}")


def _text(value: str) -> bytes:
    return struct.pack("<Q", len(value)) + value.encode("utf-16-le")


def _record(layout: int) -> bytes:
    to_max_speed, to_injury, to_stats = _GAPS[layout]
    is_old = layout in _OLD_LAYOUTS
    unused_stats = 0 if layout == _FIRST_LAYOUT else 4
    head = struct.pack("<IiQfi" if layout == _WIDE_KEY_LAYOUT else "<HiQfi", _CHARACTER, _LEVEL, 5000, 1630.0, 3400)
    stun = struct.pack("<h", _STUN_GAUGE) if is_old else b""
    body = (
        bytes(20) + struct.pack("<f", 0.0)
        + bytes(20) + struct.pack("<4iqf", 5, 5, 5, 5, 1_800_000, 1.0)
        + bytes(to_max_speed) + struct.pack("<3i", 10, 10, 10)
        + bytes(to_injury) + struct.pack("<f", 0.5)
        + bytes(to_stats) + struct.pack("<4i", *_MOVE_STATS) + bytes(4 * unused_stats)
    )
    attacks = (_text("1D1") + struct.pack("<f", 2.0)) * 3
    damage_rate = struct.pack("<i", _DAMAGE_RATE) if is_old else b""
    dice = _text(_DICE) * 6 + _text("") * unused_stats
    return head + stun + body + attacks + bytes(48) + damage_rate + dice


def _files(record: bytes, layout: int) -> tuple[bytes, bytes]:
    """A data file holding `record` and its one-row offset file."""
    index_row = "<4I" if layout == _WIDE_KEY_LAYOUT else "<HHII"
    offset_data = struct.pack("<I", 1) + struct.pack(index_row, _CHARACTER, _LEVEL, _RECORD_START, len(record))
    return struct.pack("<I", 1) + record, offset_data


@_BY_LAYOUT
def test_each_layout_reads_its_record(layout: LevelLayout) -> None:
    number = layout.number
    (record,) = parse_servantexperience_records(*_files(_record(number), number))

    is_old = number in _OLD_LAYOUTS
    unused_stats = 0 if number == _FIRST_LAYOUT else 4
    assert (record["character_id"], record["level"], record["exp"]) == (_CHARACTER, _LEVEL, 5000)
    assert (record["max_hp"], record["max_mp"], record["max_weight"]) == (1630, 3400, 1_800_000)
    assert (record["acceleration"], record["turn"], record["cannon_stats"]) == (1_375_000, 1_225_000, [0] * unused_stats)
    assert (record["max_varied_speed"], record["injury_hp_regen"]) == ([10, 10, 10], 0.5)
    assert (record["attack_dice"], record["accuracy"]) == (["1D1"] * 3, [2.0] * 3)
    assert record["growth_dice"] == [_DICE] * 6 + [""] * unused_stats
    assert record["stun_gauge"] == (_STUN_GAUGE if is_old else None)
    assert record["damage_rate"] == (_DAMAGE_RATE if is_old else None)


@_BY_LAYOUT
def test_a_record_of_no_layout_raises(layout: LevelLayout) -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_servantexperience_records(*_files(_record(layout.number) + bytes(2), layout.number))
