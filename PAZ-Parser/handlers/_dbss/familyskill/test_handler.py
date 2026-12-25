"""The family skill levels in both layouts, on small built files."""

from __future__ import annotations

import struct

import pytest

from _common.pabr_offset import parse_pabr_u32_offset_rows
from _common.row_table import ERROR_FIELD, RowTableHandler
from tests.loc_counter import reset_loc
from tests.offset_rows import offset_row_problems
from tests.table_builders import (
    counted_file,
    file_html,
    file_records,
    offset_rows,
    pabr_file,
    registered_handler,
    str8,
    str16,
)
from .parser import FILE_NAME, OFFSET_FILE, parse_familyskill_records
from .text import module_value_text


_ICON = "renewal/PcRemaster/Remaster_Edana_01.dds"
_BACKGROUND = "renewal/PcRemaster/Remaster_Edana_00.dds"
_NAME, _DESCRIPTION = "\uacf5\uaca9\ub825", "\uc99d\uac00"
_TAIL = struct.pack("<I", 0)


def _row(key: int, level: int, module: tuple[int, int, int, int], tail: bytes = _TAIL) -> bytes:
    return b"".join(
        (
            struct.pack("<II", key, level),
            str16(_NAME),
            str16(_DESCRIPTION),
            struct.pack("<BIII", *module),
            str8(_ICON),
            str8(_BACKGROUND),
            struct.pack("<8I", 1, 244, 64, 306, 247, 1, 328, 81),
            tail,
        )
    )


_SKILLS = ((1, 0, (0, 1, 5, 5)), (8, 1, (3, 5000, 20, 25)))
_ROWS = [_row(*skill) for skill in _SKILLS]
_DATA = counted_file(_ROWS)
# Layout 1 has no u32 after the icon areas.
_OLD_DATA = counted_file([_row(*skill, tail=b"") for skill in _SKILLS])
_OFFSET_DATA = pabr_file(counted_file(offset_rows([struct.pack("<I", skill[0]) for skill in _SKILLS], _ROWS)))


def test_rows_read_in_file_order() -> None:
    first, second = parse_familyskill_records(_DATA)
    assert first == {
        "family_skill_key": 1,
        "level": 0,
        "name_kr": _NAME,
        "description_kr": _DESCRIPTION,
        "module_no": 0,
        "module_param": 1,
        "need_point": 5,
        "limit_grade": 5,
        "icon_path": _ICON,
        "icon_background_path": _BACKGROUND,
        "background_uv": [1, 244, 64, 306],
        "default_background_uv": [247, 1, 328, 81],
        "unknown_icon_background_path_20": 0,
    }
    assert (second["family_skill_key"], second["module_param"], second["limit_grade"]) == (8, 5000, 25)


def test_layout_1_rows_lack_only_the_last_field() -> None:
    newer = [{**record} for record in parse_familyskill_records(_DATA)]
    for record in newer:
        del record["unknown_icon_background_path_20"]
    assert parse_familyskill_records(_OLD_DATA) == newer


@pytest.mark.parametrize(("module_no", "param", "text"), [(0, 1, "+1"), (1, 1, "+1"), (2, 5, "0.05%"), (3, 5000, "0.5%")])
def test_the_effect_value_uses_the_unit_of_its_module(module_no: int, param: int, text: str) -> None:
    assert module_value_text(module_no, param) == text


def test_the_page_falls_back_to_the_korean_name_and_counts_levels_from_1() -> None:
    reset_loc()
    records = file_records(FILE_NAME, _DATA)
    html = file_html(FILE_NAME, records)
    handler = registered_handler(FILE_NAME)
    assert isinstance(handler, RowTableHandler)
    assert records[0]["name"] == _NAME
    assert [handler.cells(record)[4] for record in records] == ["1", "2"]
    assert "2 family skills" in html and "Marketplace Fee Cut" in html


@pytest.mark.parametrize("data", [_DATA[:-1], _OLD_DATA[:-1], _DATA + b"\x00", b"\x01"])
def test_a_file_of_another_length_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_familyskill_records(data)
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]


def test_offset_rows_point_at_their_rows() -> None:
    assert not offset_row_problems(_DATA, parse_pabr_u32_offset_rows(_OFFSET_DATA), struct.Struct("<I"))


def test_the_offset_handler_names_the_key() -> None:
    records = file_records(OFFSET_FILE, _OFFSET_DATA)
    assert [record["family_skill_key"] for record in records] == [1, 8]
