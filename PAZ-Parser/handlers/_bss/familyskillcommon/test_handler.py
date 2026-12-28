"""The family skill settings, on a small built file."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD
from tests.loc_counter import reset_loc
from tests.table_builders import counted_file, file_html, file_records, pabr_file
from .parser import FILE_NAME, parse_familyskillcommon_file


_TEXT = "<PAColor0xFFFFE400>\uac00\ubb38"
_LINES = ((1, 5), (2, 6), (3, 7), (4, 8))


def _file(levels: list[tuple[int, int]], lines: tuple[tuple[int, ...], ...] = _LINES) -> bytes:
    body = struct.pack("<III", 200, 0, 4)
    body += counted_file([struct.pack("<II", *row) for row in levels])
    body += counted_file([struct.pack("<Iq", 0, 10_000), struct.pack("<Iq", 1, 12_500)])
    body += b"".join(counted_file([struct.pack("<I", key) for key in line]) for line in lines)
    return pabr_file(body, (_TEXT,))


_DATA = _file([(60, 1), (61, 5)])


def test_the_file_holds_the_cap_the_lists_and_the_skill_lines() -> None:
    parsed = parse_familyskillcommon_file(_DATA)
    assert (parsed.max_skill_point, parsed.description_kr, parsed.max_skill_level) == (200, _TEXT, 4)
    assert parsed.level_grades == [{"level": 60, "grade_point": 1}, {"level": 61, "grade_point": 5}]
    assert parsed.experiences[1] == {"total_point": 1, "require_experience": 12_500}
    assert parsed.skill_lines == [list(line) for line in _LINES]


def test_the_level_list_can_be_empty() -> None:
    assert parse_familyskillcommon_file(_file([])).level_grades == []


def test_each_list_entry_is_a_row() -> None:
    reset_loc()
    records = file_records(FILE_NAME, _DATA)
    html = file_html(FILE_NAME, records)

    sections = [record["section"] for record in records]
    assert sections == ["max_skill_point", *["level_grades"] * 2, *["experiences"] * 2, *["skill_lines"] * 4]
    assert records[-1]["text"] == "4, 8"
    assert "12,500" in html and "PAColor" not in html


@pytest.mark.parametrize("data", [_DATA[:-1], _file([], _LINES[:3]), _file([], (*_LINES, (9,))), b""])
def test_a_file_of_another_shape_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_familyskillcommon_file(data)
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]
