"""The item mesh table of clients before `itemmeshstaticstatus.bss`, on small built files."""

from __future__ import annotations

import struct

import pytest

from _common.pabr_offset import parse_pabr_offset_rows
from _common.row_table import ERROR_FIELD
from tests.offset_rows import offset_row_problems
from tests.table_builders import counted_file, file_html, file_records, offset_rows, pabr_file, str8
from .parser import FILE_NAME, OFFSET_FILE, parse_itemmesh_dbss_records


_SWORD = "1_pc/1_phm/weapon/1_onehandsword/phm_01_ohs_0017_r.pac"
_ROD = "1_pc/0_com/weapon/0_com/com_fishingrod.pac"


def _row(key: int, mesh_file: str, materials: tuple[int, int, int], effect_file: str, flags: tuple[int, int]) -> bytes:
    return struct.pack("<H", key) + str8(mesh_file) + bytes(materials) + str8(effect_file) + bytes(flags)


_ROWS = (
    _row(101, _SWORD, (3, 1, 2), "", (0, 1)),
    _row(48879, _ROD, (0, 0, 0), "O_FishingRod_01A", (1, 0)),
)
_KEYS = tuple(row[:2] for row in _ROWS)
_DATA = counted_file(_ROWS)
_OFFSET_DATA = pabr_file(counted_file(offset_rows(_KEYS, _ROWS)))


# Layout 1: the same rows with string table indexes in a PABR file.
_REF_ROW = struct.Struct("<HI3BI2B")
_REF_STRINGS = (_SWORD, "", _ROD, "O_FishingRod_01A")
_REF_DATA = pabr_file(
    counted_file((_REF_ROW.pack(101, 0, 3, 1, 2, 1, 0, 1), _REF_ROW.pack(48879, 2, 0, 0, 0, 3, 1, 0))), _REF_STRINGS
)


def test_rows_read_in_file_order() -> None:
    sword, rod = parse_itemmesh_dbss_records(_DATA)

    assert sword == {
        "mesh_key": 101,
        "mesh_file": _SWORD,
        "weapon_material": 3,
        "weapon_material_convert_key": 1,
        "armor_material": 2,
        "effect_file": "",
        "adult": 0,
        "effects_change_type": 1,
    }
    assert (rod["mesh_key"], rod["effect_file"], rod["adult"]) == (48879, "O_FishingRod_01A", 1)


def test_layout_1_reads_the_same_rows_through_its_string_table() -> None:
    assert parse_itemmesh_dbss_records(_REF_DATA) == parse_itemmesh_dbss_records(_DATA)


def test_the_page_shows_the_labels_of_the_bss_table() -> None:
    records = file_records(FILE_NAME, _DATA)
    html = file_html(FILE_NAME, records)

    assert "Mesh Key" in html and "2 item meshes" in html
    assert _SWORD in html and "O_FishingRod_01A" in html
    assert records[0]["effect_file"] is None


@pytest.mark.parametrize(
    "data",
    [_DATA[:-1], _DATA + b"\x00", b"\x01", _REF_DATA[:-1]],
    ids=["cut", "extra byte", "no count", "cut Layout 1"],
)
def test_a_file_of_another_length_fails(data: bytes) -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_itemmesh_dbss_records(data)


def test_a_cut_file_gives_the_error_record() -> None:
    (record,) = file_records(FILE_NAME, _DATA[:-1])
    assert "itemmesh.dbss could not be parsed" in record[ERROR_FIELD]


def test_offset_rows_point_at_their_rows() -> None:
    assert not offset_row_problems(_DATA, parse_pabr_offset_rows(_OFFSET_DATA), struct.Struct("<H"))


def test_the_offset_handler_names_the_key() -> None:
    records = file_records(OFFSET_FILE, _OFFSET_DATA)
    assert [record["mesh_key"] for record in records] == [101, 48879]
    assert records[0] == {"mesh_key": 101, "data_offset": 4, "data_size": len(_ROWS[0])}
