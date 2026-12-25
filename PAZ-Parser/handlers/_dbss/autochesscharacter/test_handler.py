"""`autochesscharacter.dbss`, read from a file built here: the live client does not ship it."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry

from .handler import AutoChessCharacterHandler, auto_chess_character_offset_handler
from .parser import (
    FIELDS,
    FILE_NAME,
    OFFSET_FILE,
    ROW,
    parse_autochesscharacter_records,
    parse_autochesscharacteroffset_records,
)


_COUNT = struct.Struct("<I")
_ENTRY = PazEntry("", f"gamecommondata/binary/{FILE_NAME}", 0, 0, 0, 0, 0)
_OFFSET_ENTRY = PazEntry("", f"gamecommondata/binary/{OFFSET_FILE}", 0, 0, 0, 0, 0)


def _values(character: int, grade: int) -> tuple:
    return (character, grade, 4, 10.5, 2.0, 3.0, 5, 1, 6, 7, 8, 9)


def _file(*groups: list[tuple]) -> bytes:
    body = b"".join(_COUNT.pack(len(rows)) + b"".join(ROW.pack(*row) for row in rows) for rows in groups)
    return _COUNT.pack(len(groups)) + body


_FILE = _file([_values(28601, 0), _values(28601, 1)], [_values(28602, 0)])


def test_every_group_gives_one_record_per_grade() -> None:
    records = parse_autochesscharacter_records(_FILE)

    assert [(r["character_index"], r["grade"]) for r in records] == [(28601, 0), (28601, 1), (28602, 0)]
    assert records[0] == dict(zip(FIELDS, _values(28601, 0)))


def test_the_offset_file_gives_each_row_its_character() -> None:
    rows = struct.pack("<III", 0, 8, ROW.size) + struct.pack("<III", 1, 8 + ROW.size, ROW.size)
    data = _COUNT.pack(1) + struct.pack("<HI", 28601, 2) + rows

    assert parse_autochesscharacteroffset_records(data) == [
        {"character_index": 28601, "grade": 0, "offset": 8, "size": ROW.size},
        {"character_index": 28601, "grade": 1, "offset": 8 + ROW.size, "size": ROW.size},
    ]
    with pytest.raises(ValueError):
        parse_autochesscharacteroffset_records(data[:-1])


@pytest.mark.parametrize("data", [_FILE[:-1], _FILE + b"\x00"], ids=["truncated", "longer"])
def test_a_wrong_size_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_autochesscharacter_records(data)
    (record,) = AutoChessCharacterHandler().get_records(data, _ENTRY, {})
    assert FILE_NAME in record["_error"]


def test_the_page_drops_the_decimals_of_whole_floats() -> None:
    handler = AutoChessCharacterHandler()
    html = handler.render_records_page(handler.get_records(_FILE, _ENTRY, {}), 0, 1)
    assert "10.5" in html and "2.0" not in html


def test_a_file_without_groups_renders() -> None:
    empty = _COUNT.pack(0)
    assert AutoChessCharacterHandler().get_records(empty, _ENTRY, {}) == []
    assert auto_chess_character_offset_handler().get_records(empty, _OFFSET_ENTRY, {}) == []
