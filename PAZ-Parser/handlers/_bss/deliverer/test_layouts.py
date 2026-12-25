"""All three documented Row layouts read back from a small built file."""

from __future__ import annotations

import struct

import pytest

from .parser import WAYPOINT_SLOTS, parse_deliverer_records

_U32 = struct.Struct("<I")
# Velia Freight Wagon on route 1.
_VELIA_WAGON = 522
_STRINGS = ("WorldMap/WorldMap_Cart.pam", "loopline_1", "")
_WAGON = 1


def _file(layout: int) -> bytes:
    waypoints = (1,) + (2,) * (WAYPOINT_SLOTS - 1)
    keys = "II" if layout == 3 else "HH"
    row = struct.pack(f"<{keys}IIqI{WAYPOINT_SLOTS}I", _VELIA_WAGON, _VELIA_WAGON, 1, 30, 10, 0, *waypoints)
    if layout >= 2:
        row += struct.pack("<BB", _WAGON, 0)
    rows = _U32.pack(1) + row
    table = _U32.pack(len(_STRINGS)) + b"".join(
        struct.pack("<BI", 1, len(text) * 2) + text.encode("utf-16-le") for text in _STRINGS
    )
    return b"PABR" + rows + table + _U32.pack(4 + len(rows)) + _U32.pack(0)


@pytest.mark.parametrize("layout", [3, 2, 1])
def test_each_layout_reads_the_same_carrier(layout: int) -> None:
    (record,) = parse_deliverer_records(_file(layout))

    assert (record["character_key"], record["delivery_route"], record["fee"]) == (_VELIA_WAGON, 1, 10)
    assert (record["object_file"], record["waypoint_names"]) == (_STRINGS[0], ["loopline_1"])


def test_layout_1_has_no_type() -> None:
    assert parse_deliverer_records(_file(3))[0]["deliverer_type"] == _WAGON
    assert parse_deliverer_records(_file(2))[0]["deliverer_type"] == _WAGON
    assert parse_deliverer_records(_file(1))[0]["deliverer_type"] is None
