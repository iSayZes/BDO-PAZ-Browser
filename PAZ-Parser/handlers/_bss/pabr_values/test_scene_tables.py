"""The tables of `scene_tables.py`, read back from small built files: the live client ships none of them."""

from __future__ import annotations

import struct

import pytest

from tests.table_builders import pabr_file

from _common.string_hash import ascii_key_hash
from .parser import parse_value_table
from .scene_tables import SCENE_TABLES


_TABLES = {value_table.file_name: value_table for value_table in SCENE_TABLES}
_AREA_EVENT = "areaeventcalltable.bss"
_LOADING_MOVIE = "loadingmoviepathinfo.bss"
_CUTSCENE = "newcutscenedatatable.bss"
_REGION_KEYS = "regiondropitemsortedregionkey.bss"
_CUTSCENE_NAME = "CS_Tutorial_00_Illezra_0001"

_COUNT_1 = struct.pack("<I", 1)
_EVENT_ROW = struct.pack("<3fIfBI", 11959.0, -4695.0, 56431.0, 1, 200.0, 1, 0)
_CUTSCENE_ROW = struct.pack("<H5I", 230, ascii_key_hash(_CUTSCENE_NAME), 1, 2, 3, 0)
_CUTSCENE_STRINGS = ("", f"{_CUTSCENE_NAME}.pas", "checkposition(1, 2, 3, 250);", "acceptquest(12030, 1);")

_FILES = {
    (_AREA_EVENT, 2): pabr_file(_COUNT_1 + _EVENT_ROW + struct.pack("<qq", 3, 0), ["JUMP_P_C_FALL"]),
    (_AREA_EVENT, 1): pabr_file(_COUNT_1 + _EVENT_ROW, ["JUMP_P_C_FALL"]),
    (_LOADING_MOVIE, 2): pabr_file(_COUNT_1 + struct.pack("<BIII", 11, 1, 0, 2), ["", "a.bk2", "a.dds"]),
    (_LOADING_MOVIE, 1): pabr_file(_COUNT_1 + struct.pack("<BII", 11, 1, 0), ["", "a.bk2"]),
    (_CUTSCENE, 2): pabr_file(_COUNT_1 + _CUTSCENE_ROW + struct.pack("<I", 101), _CUTSCENE_STRINGS),
    (_CUTSCENE, 1): pabr_file(_COUNT_1 + _CUTSCENE_ROW, _CUTSCENE_STRINGS),
    (_REGION_KEYS, 1): struct.pack("<I3H", 3, 289, 284, 253),
}


def _records(name: str, layout: int) -> list[dict]:
    return parse_value_table(_FILES[name, layout], _TABLES[name])


def test_no_scene_table_is_live() -> None:
    assert not [value_table.file_name for value_table in SCENE_TABLES if value_table.is_live]


@pytest.mark.parametrize("layout", (1, 2))
def test_an_area_event_reads_in_both_layouts(layout: int) -> None:
    (record,) = _records(_AREA_EVENT, layout)

    assert (record["index"], record["position_y"], record["radius"], record["param_type"]) == (1, -4695.0, 200.0, 1)
    assert record["param_0"] == "JUMP_P_C_FALL"
    assert record.get("cool_time") == (3 if layout == 2 else None)


def test_a_loading_movie_names_its_three_paths() -> None:
    (record,) = _records(_LOADING_MOVIE, 2)

    assert record["movie_contents_type"] == 11
    assert (record["bink_path"], record["web_path"], record["image_path"]) == ("a.bk2", "", "a.dds")


def test_the_oldest_loading_movie_row_has_one_string_after_the_movie() -> None:
    (record,) = _records(_LOADING_MOVIE, 1)

    assert (record["bink_path"], record["unknown_str"]) == ("a.bk2", "")
    assert record.get("image_path") is None


@pytest.mark.parametrize("layout", (1, 2))
def test_a_cutscene_reads_in_both_layouts(layout: int) -> None:
    (record,) = _records(_CUTSCENE, layout)

    assert record["region_key"] == 230
    # The name CS_Tutorial_00_Illezra_0001 gives this key on client 1784.
    assert record["cutscene_file_name_hash"] == 0x768A3D41
    assert record["cutscene_file_name"] == f"{_CUTSCENE_NAME}.pas"
    assert (record["start_condition"], record["start_execute"], record["end_execute"]) == (*_CUTSCENE_STRINGS[2:], "")
    assert record.get("unknown_16") == (101 if layout == 2 else None)


def test_a_cutscene_table_without_rows_is_valid() -> None:
    assert parse_value_table(pabr_file(struct.pack("<I", 0)), _TABLES[_CUTSCENE]) == []


def test_the_region_keys_keep_their_order() -> None:
    assert [record["region_key"] for record in _records(_REGION_KEYS, 1)] == [289, 284, 253]


@pytest.mark.parametrize(("name", "layout"), _FILES)
def test_a_truncated_file_raises(name: str, layout: int) -> None:
    with pytest.raises(ValueError):
        parse_value_table(_FILES[name, layout][:-1], _TABLES[name])
