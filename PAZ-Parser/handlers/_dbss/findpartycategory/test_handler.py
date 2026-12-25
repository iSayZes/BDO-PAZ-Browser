"""The party finder category tables in their three layouts, on small built files."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD
from tests.offset_rows import offset_row_problems
from tests.table_builders import counted_file, file_html, file_records, offset_rows, pabr_file, str16
from .parser import MAIN_CATEGORY, SUB_CATEGORY, parse_findparty_offset_rows, parse_findparty_records


_NAMES = {1: "\uc0ac\ub0e5", 2: "\uc758\ub8b0", 7: "\uae30\ud0c0"}
_KEYS = [struct.pack("<I", key) for key in _NAMES]
_INLINE_ROWS = [struct.pack("<I", key) + str16(name) for key, name in _NAMES.items()]
_ROWS = [row + bytes(4) for row in _INLINE_ROWS]
_NEWEST = counted_file(_ROWS)
_NO_TAIL = counted_file(_INLINE_ROWS)
_PABR = pabr_file(counted_file([key + struct.pack("<I", ref) for ref, key in enumerate(_KEYS)]), list(_NAMES.values()))


@pytest.mark.parametrize(
    ("data", "tail"),
    [(_NEWEST, 0), (_NO_TAIL, None), (_PABR, None)],
    ids=["layout3", "layout2", "layout1"],
)
def test_rows_read_in_file_order(data: bytes, tail: int | None) -> None:
    records = parse_findparty_records(data, f"{MAIN_CATEGORY}.dbss")
    assert {record["category_key"]: record["category_name_kr"] for record in records} == _NAMES
    assert {record["unknown_category_name_kr_00"] for record in records} == {tail}


@pytest.mark.parametrize(
    ("file_name", "data"),
    [
        (f"{MAIN_CATEGORY}.dbss", _NEWEST),
        (f"{SUB_CATEGORY}.dbss", _NEWEST),
        (f"{MAIN_CATEGORY}.bss", _PABR),
        (f"{SUB_CATEGORY}.bss", _PABR),
    ],
)
def test_the_page_shows_every_name(file_name: str, data: bytes) -> None:
    html = file_html(file_name, file_records(file_name, data))
    assert all(name in html for name in _NAMES.values())


@pytest.mark.parametrize("data", [_NEWEST[:-1], _NO_TAIL[:-1], _PABR[:-1], _NEWEST + b"\x00", b"\x01"])
def test_a_file_of_another_length_gives_the_error_record(data: bytes) -> None:
    file_name = f"{SUB_CATEGORY}.dbss"
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_findparty_records(data, file_name)
    (record,) = file_records(file_name, data)
    assert f"{file_name} could not be parsed" in record[ERROR_FIELD]


@pytest.mark.parametrize("category", [MAIN_CATEGORY, SUB_CATEGORY])
def test_offset_rows_point_at_their_rows(category: str) -> None:
    offset_data = counted_file(offset_rows(_KEYS, _ROWS))
    assert not offset_row_problems(_NEWEST, parse_findparty_offset_rows(offset_data), struct.Struct("<I"))
    records = file_records(f"{category}offset.dbss", offset_data)
    assert [record["category_key"] for record in records] == list(_NAMES)
