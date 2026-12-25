"""Checks on small built files: clients up to 2907 ship the table, the live client has none."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry

from .handler import InstanceDungeonPcHandler, instance_dungeon_pc_offset_handler
from .parser import (
    FILE_NAME,
    LAYOUTS,
    OFFSET_FILE,
    PcLayout,
    parse_instancedungeonpc_records,
    parse_instancedungeonpcoffset_rows,
)


_CLASSES = (15, 4)
_DICE = "1d6"


def _entry(name: str) -> PazEntry:
    return PazEntry("", f"gamecommondata/binary/{name}", 0, 0, 0, 0, 0)


def _stats(hp: int) -> bytes:
    """A row from `hp` on. The defense values count up from 0."""
    dice = struct.pack("<Q", len(_DICE)) + _DICE.encode("utf-16-le")
    attacks = b"".join(dice + struct.pack("<f", accuracy) for accuracy in (1.0, 2.0, 3.0))
    return struct.pack("<4I", hp, 100, 5, 0) + attacks + struct.pack("<12f", *range(12)) + struct.pack("<I", 1_000_000)


def _files(layout: PcLayout) -> tuple[bytes, bytes]:
    """The table and its offset companion, whose offsets point at `hp`."""
    data = struct.pack("<I", len(_CLASSES))
    index = struct.pack("<I", len(_CLASSES))
    for class_type in _CLASSES:
        data += bytes([class_type]) if layout.has_class_type else b""
        stats = _stats(1000 + class_type)
        index += struct.pack("<BII", class_type, len(data), len(stats))
        data += stats
    return data, index


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout-{layout.number}")
def test_every_layout_reads_its_own_rows(layout: PcLayout) -> None:
    records = parse_instancedungeonpc_records(*_files(layout))
    assert [record["class_type"] for record in records] == list(_CLASSES)
    first = records[0]
    assert first["hp"] == 1000 + _CLASSES[0]
    assert (first["melee_attack_dice"], first["magic_accuracy"]) == (_DICE, 3.0)
    assert (first["melee_evasion"], first["ranged_evasion"], first["magic_hidden_damage_reduction"]) == (0.0, 4.0, 11.0)


def test_the_older_layout_has_no_class_without_its_companion() -> None:
    newest, oldest = LAYOUTS
    assert [r["class_type"] for r in parse_instancedungeonpc_records(_files(newest)[0])] == list(_CLASSES)
    assert [r["class_type"] for r in parse_instancedungeonpc_records(_files(oldest)[0])] == [None, None]


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout-{layout.number}")
def test_offset_rows_point_at_the_stats(layout: PcLayout) -> None:
    data, index = _files(layout)
    rows = parse_instancedungeonpcoffset_rows(index)
    assert [row.offset for row in rows] == [record["data_offset"] for record in parse_instancedungeonpc_records(data)]
    assert rows[-1].offset + rows[-1].size == len(data)
    records = instance_dungeon_pc_offset_handler().get_records(index, _entry(OFFSET_FILE), {})
    assert [record["class_type"] for record in records] == list(_CLASSES)


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout-{layout.number}")
def test_the_table_shows_the_three_attack_types_in_one_cell(layout: PcLayout) -> None:
    handler = InstanceDungeonPcHandler()
    handler.lang = "en"
    data, index = _files(layout)
    entry = _entry(FILE_NAME)
    assert handler.companions(entry) == [f"gamecommondata/binary/{OFFSET_FILE}"]
    records = handler.get_records(data, entry, {OFFSET_FILE: index})
    assert set(handler.sortable_fields()) <= records[0].keys()
    html = handler.render_records_page(records, 0, len(records))
    assert "1d6 / 1d6 / 1d6" in html
    assert "0 / 4 / 8" in html


def test_a_truncated_file_raises() -> None:
    data, index = _files(LAYOUTS[0])
    (record,) = InstanceDungeonPcHandler().get_records(data[:-1], _entry(FILE_NAME), {})
    assert FILE_NAME in record["_error"]
    with pytest.raises(ValueError):
        parse_instancedungeonpcoffset_rows(index[:-1])
