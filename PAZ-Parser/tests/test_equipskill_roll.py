"""Both layouts of the pet and fairy equip skill roll tables read back from a small built file."""

from __future__ import annotations

import struct

import pytest

from _common.equipskill_roll import (
    DATA_SIZE,
    LAYOUTS,
    WEIGHT_COUNT,
    RollLayout,
    parse_roll_offset_records,
    parse_roll_records,
)


_FILE = "petequipskillaquire.dbss"
_KEYS = (204, 401)
_WEIGHTS = [0, 300, *[0] * (WEIGHT_COUNT - 3), 700]


def _files(layout: RollLayout) -> tuple[bytes, bytes]:
    data = struct.pack("<I", len(_KEYS))
    offsets = data
    for key in _KEYS:
        data += struct.pack("<H", key) if layout.prefix_size else b""
        offsets += struct.pack("<HII", key, len(data), DATA_SIZE)
        data += struct.pack(f"<H{WEIGHT_COUNT}I", key, *_WEIGHTS)
    return data, offsets


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout {layout.number}")
def test_every_layout_is_read_back(layout: RollLayout) -> None:
    data, offsets = _files(layout)

    records = parse_roll_records(data, offsets, _FILE)

    assert [(r["acquire_type_id"], r["weights"], r["total_weight"]) for r in records] == [
        (key, _WEIGHTS, 1000) for key in _KEYS
    ]
    rows = parse_roll_offset_records(offsets)
    assert [row["record_start"] for row in rows] == [r["record_start"] for r in records]
    assert rows[0]["record_start"] == 4 and rows[0]["data_size"] == DATA_SIZE
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_roll_records(data + b"\x00", offsets, _FILE)


def test_a_record_under_another_key_is_rejected() -> None:
    data, offsets = _files(LAYOUTS[0])

    with pytest.raises(ValueError, match="acquire type 205 is keyed"):
        parse_roll_records(data, offsets.replace(struct.pack("<H", 204), struct.pack("<H", 205)), _FILE)
