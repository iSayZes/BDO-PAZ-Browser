"""Every documented layout read back from small built files."""

from __future__ import annotations

import struct

import pytest

from bdo_preview import set_handler_client
from .parser import LAYOUTS, ExperienceLayout, parse_experience_records


_COUNT = struct.Struct("<I")
# Byte 1 of a u8 class type is leftover memory of the build, 0x7C on client 1784.
_LEFTOVER = 0x7C
_NARROW_CLASS_LAYOUTS = range(1, 7)
# Offsets in a level record of ap_bonus and max_varied_speed (the doc's Level Record and Stat Body).
_AP_BONUS_AT = {11: 0xA8, 10: 0x98, 9: 0x90, 8: 0x90, 7: 0x9C, 6: 0x9E, 5: 0x9E, 4: 0x9E, 3: 0x9E, 2: None, 1: None}
_MAX_VARIED_SPEED_AT = {
    11: 0x90, 10: 0x88, 9: 0x80, 8: 0x80, 7: 0x8C, 6: 0x8E, 5: 0x8E, 4: 0x8E, 3: 0x8E, 2: 0x8E, 1: 0x8E,
}
_MAX_MP_AT = {11: 0x2C, 10: 0x2C}
_OLD_MAX_MP_AT = 0x24
_BY_LAYOUT = pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout {layout.number}")


def _record(layout: ExperienceLayout, class_type: int, level: int) -> bytes:
    record = bytearray(layout.record_size)
    layout.head.pack_into(record, 0, class_type, level, 0)
    if layout.number in _NARROW_CLASS_LAYOUTS:
        record[1] = _LEFTOVER
    struct.pack_into("<i", record, _MAX_MP_AT.get(layout.number, _OLD_MAX_MP_AT), 1)
    struct.pack_into("<3i", record, _MAX_VARIED_SPEED_AT[layout.number], 1, 2, 3)
    ap_bonus_at = _AP_BONUS_AT[layout.number]
    if ap_bonus_at is not None:
        struct.pack_into("<f", record, ap_bonus_at, float(level))
    return bytes(record)


def _file(layout: ExperienceLayout, *class_types: int, levels: int = 2) -> bytes:
    """PABR, one group per class, the empty groups and an empty string table."""
    groups = b"".join(
        _COUNT.pack(levels) + b"".join(_record(layout, class_type, level) for level in range(levels))
        for class_type in class_types
    )
    body = b"PABR" + groups + bytes(layout.empty_groups_size)
    return body + _COUNT.pack(0) + _COUNT.pack(len(body)) + bytes(4)


@_BY_LAYOUT
def test_each_layout_reads_its_groups(layout: ExperienceLayout) -> None:
    records = parse_experience_records(_file(layout, 0, 51))

    assert [(r["class_type"], r["level"]) for r in records] == [(0, 0), (0, 1), (51, 0), (51, 1)]
    assert {r["max_mp"] for r in records} == {1}
    assert all(r["max_varied_speed"] == [1, 2, 3] for r in records)
    has_ap_bonus = _AP_BONUS_AT[layout.number] is not None
    assert [r["ap_bonus"] for r in records] == ([0, 1, 0, 1] if has_ap_bonus else [None] * 4)


@pytest.mark.parametrize("client", [3021, 3464])
def test_max_mp_tells_the_two_236_byte_records_apart(client: int) -> None:
    """Layouts 10 and 7 read their own file whichever of the two is tried first."""
    set_handler_client(client)
    for layout in LAYOUTS:
        if layout.shares_record_size:
            (_, level_1) = parse_experience_records(_file(layout, 0))
            assert (level_1["max_mp"], level_1["ap_bonus"]) == (1, 1)


def test_classes_that_do_not_rise_are_rejected() -> None:
    with pytest.raises(ValueError, match="class 2 follows class 5"):
        parse_experience_records(_file(LAYOUTS[0], 5, 2))
