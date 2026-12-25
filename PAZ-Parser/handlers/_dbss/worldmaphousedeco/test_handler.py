"""Both documented Row layouts read back from small built files: the live client ships the table as a .bss."""

from __future__ import annotations

import struct

import pytest

from tests.offset_rows import offset_row_problems

from .handler import WorldMapHouseDecoDbssHandler
from .parser import parse_worldmaphousedeco_dbss_records, parse_worldmaphousedecooffset_rows


_U16 = struct.Struct("<H")
_MODELS = {2012: "Worldmap_Guild_Citadel_C", 2008: "Worldmap_Guild_Tent_A"}


def _row(layout: int, key: int, model: str) -> bytes:
    keys = _U16.pack(key) * layout
    return keys + struct.pack("<Q", len(model)) + model.encode("ascii") + struct.pack("<I", 1)


def _table(layout: int) -> bytes:
    return struct.pack("<I", len(_MODELS)) + b"".join(_row(layout, key, model) for key, model in _MODELS.items())


def _index(layout: int) -> bytes:
    """The index file, pointing at the last copy of each key."""
    lead = _U16.size * (layout - 1)
    entries, offset = b"", 4
    for key, model in _MODELS.items():
        size = len(_row(layout, key, model))
        entries += struct.pack("<HII", key, offset + lead, size - lead)
        offset += size
    return struct.pack("<I", len(_MODELS)) + entries


@pytest.mark.parametrize("layout", (1, 2))
def test_each_layout_reads_the_same_rows(layout: int) -> None:
    records = parse_worldmaphousedeco_dbss_records(_table(layout))

    assert {record["character_key"]: record["world_map_object_file"] for record in records} == _MODELS
    assert {record["object_change_level"] for record in records} == {1}
    for record in records:
        assert record["character_key_dup"] == (None if layout == 1 else record["character_key"])


@pytest.mark.parametrize("layout", (1, 2))
def test_the_index_points_at_every_row(layout: int) -> None:
    rows = parse_worldmaphousedecooffset_rows(_index(layout))

    assert offset_row_problems(_table(layout), rows, _U16, lead=_U16.size * (layout - 1)) == []


@pytest.mark.parametrize("layout", (1, 2))
def test_a_truncated_file_names_every_layout(layout: int) -> None:
    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 2: .*; Layout 1: "):
        parse_worldmaphousedeco_dbss_records(_table(layout)[:-1])


def test_the_handler_shows_the_model() -> None:
    handler = WorldMapHouseDecoDbssHandler()
    handler.lang = "en"
    records = handler.read_records(_table(2), {})

    assert _MODELS[2008] in handler.render_records_page(records, 0, len(records))
