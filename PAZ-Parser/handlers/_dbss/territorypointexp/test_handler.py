"""The explore and support point EXP tables in their six layouts, on small built files."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD
from tests.loc_counter import reset_loc
from tests.offset_rows import offset_row_problems
from tests.table_builders import counted_file, file_html, file_records, offset_rows, pabr_file, str16
from .parser import (
    EXPLORE_POINT,
    SUPPORT_POINT,
    PointExpLayout,
    PointExpTable,
    parse_point_exp_offset_rows,
    parse_point_exp_records,
)


_TABLES = (EXPLORE_POINT, SUPPORT_POINT)
_CASES = [
    pytest.param(table, layout, id=f"{table.points_field}-layout{layout.number}")
    for table in _TABLES
    for layout in table.layouts
]
_NAMES = {1: "\uc138\ub80c\ub514\uc544", 0: "\ubc1c\ub808\ub178\uc2a4\ub839"}
_ITEM_KEY = 31
_KEY = struct.Struct("<H")


def _level(layout: PointExpLayout, index: int) -> bytes:
    values = (index * 25, 100 + index, _ITEM_KEY)
    has_item = layout.level.format.endswith("I")
    raw = bytearray(layout.level.pack(*values[: 3 if has_item else 2]))
    if "x" in layout.level.format:
        # The client leaves the padding uninitialised.
        raw[2:8] = b"\x51\x5c\xf9\x01\x00\x7f"
    return bytes(raw)


def _row(table: PointExpTable, layout: PointExpLayout, ref: int, key: int, name: str) -> bytes:
    return b"".join(
        (
            _KEY.pack(key) * (2 if layout.has_key_dup else 1),
            struct.pack("<I", ref) if layout.is_pabr else str16(name),
            *(_level(layout, index) for index in range(table.level_count)),
            bytes(4) if layout.has_tail else b"",
        )
    )


def _rows(table: PointExpTable, layout: PointExpLayout) -> list[bytes]:
    return [_row(table, layout, ref, key, name) for ref, (key, name) in enumerate(_NAMES.items())]


def _file(table: PointExpTable, layout: PointExpLayout) -> bytes:
    body = counted_file(_rows(table, layout))
    return pabr_file(body, list(_NAMES.values())) if layout.is_pabr else body


@pytest.mark.parametrize(("table", "layout"), _CASES)
def test_records_read_in_every_layout(table: PointExpTable, layout: PointExpLayout) -> None:
    records = parse_point_exp_records(_file(table, layout), table)
    assert {record["territory_key"]: record["territory_name"] for record in records} == _NAMES
    has_item = layout.level.format.endswith("I")
    for record in records:
        assert record["unknown_end"] == (0 if layout.has_tail else None)
        assert record["levels"] == [
            {table.points_field: index * 25, "exp": 100 + index, "item_key": _ITEM_KEY if has_item else None}
            for index in range(table.level_count)
        ]


@pytest.mark.parametrize(("table", "layout"), _CASES)
def test_a_file_of_another_length_gives_the_error_record(table: PointExpTable, layout: PointExpLayout) -> None:
    data = _file(table, layout)[:-1]
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_point_exp_records(data, table)
    (record,) = file_records(table.file_name, data)
    assert f"{table.file_name} could not be parsed" in record[ERROR_FIELD]


@pytest.mark.parametrize("table", _TABLES, ids=lambda table: table.points_field)
def test_a_second_key_that_differs_is_no_known_layout(table: PointExpTable) -> None:
    row = bytearray(_rows(table, table.layouts[0])[0])
    row[_KEY.size] ^= 1
    with pytest.raises(ValueError, match="its second key differs"):
        parse_point_exp_records(counted_file([bytes(row)]), table)


@pytest.mark.parametrize("table", _TABLES, ids=lambda table: table.points_field)
def test_the_page_falls_back_to_the_name_in_the_file(table: PointExpTable) -> None:
    reset_loc()
    for file_name, layout in ((table.file_name, table.layouts[0]), (table.old_file_name, table.layouts[-1])):
        records = file_records(file_name, _file(table, layout))
        html = file_html(file_name, records)
        assert [record["territory"] for record in records] == list(_NAMES.values())
        assert all(name in html for name in _NAMES.values())


@pytest.mark.parametrize("table", _TABLES, ids=lambda table: table.points_field)
def test_offset_rows_point_at_the_second_key(table: PointExpTable) -> None:
    rows = _rows(table, table.layouts[0])
    index = offset_rows([_KEY.pack(key) for key in _NAMES], rows)
    # Each index row skips the first key: the offset grows by its size and the size shrinks by it.
    shifted = [
        row[: _KEY.size] + struct.pack("<II", offset + _KEY.size, size - _KEY.size)
        for row in index
        for offset, size in [struct.unpack_from("<II", row, _KEY.size)]
    ]
    offset_data = counted_file(shifted)
    offset_file_rows = parse_point_exp_offset_rows(offset_data)
    assert not offset_row_problems(counted_file(rows), offset_file_rows, _KEY, lead=_KEY.size)
    records = file_records(table.offset_file, offset_data)
    assert [record["territory_key"] for record in records] == list(_NAMES)
