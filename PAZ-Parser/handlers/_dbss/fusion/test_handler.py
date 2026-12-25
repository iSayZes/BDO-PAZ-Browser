"""The campfire fusion items, on small built files."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD, RowTableHandler
from tests.table_builders import counted_file, file_html, file_records, offset_rows, registered_handler, str8
from .parser import FILE_NAME, OFFSET_FILE, parse_fusion_records, parse_fusionoffset_records


_VALUES = ((9701, 1, 1, 9701, 1, 0, 150, 0), (730, 1, 1, 730, 0, 9702, 0, 25))
_HANDLERS = ("HandleFishingUpLv1", "")
_ROWS = [struct.pack("<8I", *values) + str8(name) for values, name in zip(_VALUES, _HANDLERS, strict=True)]
_DATA = counted_file(_ROWS)
_OFFSET_DATA = counted_file(offset_rows([struct.pack("<II", *values[:2]) for values in _VALUES], _ROWS))


def test_rows_read_in_file_order() -> None:
    result, applied = parse_fusion_records(_DATA)
    assert result == {
        "fusion_item_key": 9701,
        "fusion_group": 1,
        "fusion_group_dup": 1,
        "fusion_item_key_dup": 9701,
        "result_item_key": 1,
        "apply_item_key": 0,
        "result_need_point": 150,
        "apply_point": 0,
        "incineration_handler": "HandleFishingUpLv1",
    }
    assert (applied["apply_item_key"], applied["apply_point"], applied["incineration_handler"]) == (9702, 25, "")


def test_the_page_leaves_a_missing_item_empty() -> None:
    records = file_records(FILE_NAME, _DATA)
    html = file_html(FILE_NAME, records)
    assert "2 fusion items" in html and "HandleFishingUpLv1" in html
    handler = registered_handler(FILE_NAME)
    assert isinstance(handler, RowTableHandler)
    # Result item, points needed, applied item, applied points.
    assert handler.cells(records[0])[5:7] == ["-", "-"]
    assert handler.cells(records[1])[3:5] == ["-", "-"]


@pytest.mark.parametrize("data", [_DATA[:-1], _DATA + b"\x00", b"\x01"], ids=["cut", "extra byte", "no count"])
def test_a_file_of_another_length_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_fusion_records(data)
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]


def test_offset_rows_name_the_item_and_group_of_their_row() -> None:
    rows = parse_fusionoffset_records(_OFFSET_DATA)
    assert [_DATA[row["data_offset"]:][: row["data_size"]] for row in rows] == _ROWS
    assert [(row["fusion_item_key"], row["fusion_group"]) for row in rows] == [(9701, 1), (730, 1)]


def test_a_cut_offset_file_fails() -> None:
    with pytest.raises(ValueError):
        file_records(OFFSET_FILE, _OFFSET_DATA[:-1])
