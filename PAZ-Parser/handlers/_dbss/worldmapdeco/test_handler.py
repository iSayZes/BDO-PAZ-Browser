"""The three documented Row layouts read back from small built files: the live client ships the table as a .bss."""

from __future__ import annotations

import struct

import pytest

from tests.offset_rows import offset_row_problems

from .handler import WorldMapDecoDbssHandler
from .parser import parse_worldmapdeco_dbss_records, parse_worldmapdecooffset_rows


_U16 = struct.Struct("<H")
_MODELS = {1710: "WorldMap_Valencia_VolcanoCave_02.pam", 1: "WorldMap_Velia_House_01.pam"}
_PLACE = (1130305.5, 26733.75, 409882.5, 100.0, 96.25)


def _row(layout: int, key: int, model: str) -> bytes:
    keys = _U16.pack(key) * (1 if layout == 1 else 2)
    tail = _U16.pack(1) if layout == 3 else b""
    return keys + struct.pack("<Q", len(model)) + model.encode("ascii") + struct.pack("<5f", *_PLACE) + tail


def _table(layout: int) -> bytes:
    return struct.pack("<I", len(_MODELS)) + b"".join(_row(layout, key, model) for key, model in _MODELS.items())


def _index(layout: int) -> bytes:
    """The index file: the last copy of each key, in another order than the table."""
    lead = 0 if layout == 1 else _U16.size
    entries, offset = [], 4
    for key, model in _MODELS.items():
        size = len(_row(layout, key, model))
        entries.append(struct.pack("<HII", key, offset + lead, size - lead))
        offset += size
    return struct.pack("<I", len(entries)) + b"".join(reversed(entries))


@pytest.mark.parametrize("layout", (1, 2, 3))
def test_each_layout_reads_the_same_rows(layout: int) -> None:
    records = parse_worldmapdeco_dbss_records(_table(layout))

    assert {record["deco_index"]: record["world_map_object_file"] for record in records} == _MODELS
    for record in records:
        place = ("location_x", "location_y", "location_z", "scale", "rotation")
        assert tuple(record[field] for field in place) == _PLACE
        assert record["deco_index_dup"] == (None if layout == 1 else record["deco_index"])
        assert record["unknown_world_map_object_file_14"] == (1 if layout == 3 else None)


@pytest.mark.parametrize("layout", (1, 2, 3))
def test_the_index_points_at_every_row(layout: int) -> None:
    lead = 0 if layout == 1 else _U16.size
    rows = parse_worldmapdecooffset_rows(_index(layout))

    assert offset_row_problems(_table(layout), rows, _U16, lead=lead) == []


@pytest.mark.parametrize("layout", (1, 2, 3))
def test_a_truncated_file_names_every_layout(layout: int) -> None:
    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 3: .*; Layout 2: .*; Layout 1: "):
        parse_worldmapdeco_dbss_records(_table(layout)[:-1])


def test_the_handler_shows_the_model_without_an_error() -> None:
    handler = WorldMapDecoDbssHandler()
    handler.lang = "en"
    records = handler.read_records(_table(3), {})

    assert _MODELS[1] in handler.render_records_page(records, 0, len(records))
