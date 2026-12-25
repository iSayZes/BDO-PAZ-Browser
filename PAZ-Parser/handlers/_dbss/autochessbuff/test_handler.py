"""`autochessbuff.dbss`, read from a file built here: the live client does not ship it."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry

from .handler import AutoChessBuffHandler, auto_chess_buff_offset_handler
from .parser import FILE_NAME, parse_autochessbuff_records


_ENTRY = PazEntry("", f"gamecommondata/binary/{FILE_NAME}", 0, 0, 0, 0, 0)
_CONDITION = "BattleCheckGrade(3,3);"


def _str16(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le")


def _row(index: int, name: str, description: str, condition: str, skill_no: int) -> bytes:
    texts = b"".join(_str16(text) for text in (name, description, condition))
    return struct.pack("<I", index) + texts + struct.pack("<H", skill_no)


_ROWS = [_row(0, "노랑이", "공격력", _CONDITION, 41151), _row(1, "", "", "", 41152)]
_FILE = struct.pack("<I", len(_ROWS)) + b"".join(_ROWS)


def test_each_row_keeps_its_three_texts_apart() -> None:
    first, second = parse_autochessbuff_records(_FILE)

    assert first == {
        "index": 0,
        "effect_name_kr": "노랑이",
        "description_kr": "공격력",
        "condition": _CONDITION,
        "skill_no": 41151,
    }
    assert (second["index"], second["skill_no"]) == (1, 41152)


def test_a_file_without_rows_has_no_records() -> None:
    assert parse_autochessbuff_records(struct.pack("<I", 0)) == []


@pytest.mark.parametrize("data", [_FILE[:-1], _FILE + b"\x00"], ids=["truncated", "longer"])
def test_a_wrong_size_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_autochessbuff_records(data)
    (record,) = AutoChessBuffHandler().get_records(data, _ENTRY, {})
    assert FILE_NAME in record["_error"]


def test_the_page_shows_the_condition_and_the_skill() -> None:
    handler = AutoChessBuffHandler()
    html = handler.render_records_page(handler.get_records(_FILE, _ENTRY, {}), 0, 10)
    assert _CONDITION in html and "41151" in html


def test_the_index_is_keyed_by_the_effect_index() -> None:
    data = struct.pack("<I", 1) + struct.pack("<III", 1, 4 + len(_ROWS[0]), len(_ROWS[1]))
    (record,) = auto_chess_buff_offset_handler().get_records(data, _ENTRY, {})
    assert record == {"index": 1, "data_offset": 4 + len(_ROWS[0]), "data_size": len(_ROWS[1])}
