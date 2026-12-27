"""The `.dbss` value tables and their offset files, from built files: the live client ships none of them."""

from __future__ import annotations

import struct

import pytest

from tests.value_table_files import BUILT_ROWS, value_table_file

from bdo_models import PazEntry
from bdo_preview import set_handler_client
from _bss.pabr_values.handler import PabrValuesBssHandler
from _bss.pabr_values.layout import ValueTable
from _bss.pabr_values.parser import parse_value_table
from .offsets import value_offset_handlers
from .tables import VALUE_DBSS_TABLES


_LAYOUTS = [
    pytest.param(value_table, layout, id=f"{value_table.file_name}-{layout.clients[0].first}")
    for value_table in VALUE_DBSS_TABLES
    for layout in value_table.layouts
]
_NO_ROWS = bytes(4)
_OFFSET_FILES = sorted(value_offset_handlers())
_U16_KEYED = "nationsiegestatusoffset.dbss"


def _entry(name: str) -> PazEntry:
    return PazEntry("", f"gamecommondata/binary/{name}", 0, 0, 0, 0, 0)


@pytest.mark.parametrize(("value_table", "layout"), _LAYOUTS)
def test_each_layout_reads_its_own_file(value_table: ValueTable, layout: ValueTable) -> None:
    set_handler_client(layout.clients[0].first)
    handler = PabrValuesBssHandler(value_table)
    handler.lang = "en"

    records = handler.get_records(value_table_file(layout), _entry(value_table.file_name), {})

    assert len(records) == BUILT_ROWS
    names = {field.name for field in layout.fields}
    missing = {field.name for field in value_table.fields} - names
    assert all(names <= set(record) and not missing & set(record) for record in records)
    assert handler.render_records_page(records, 0, len(records)).count("<tr") == BUILT_ROWS + 1


@pytest.mark.parametrize(("value_table", "layout"), _LAYOUTS)
def test_a_truncated_file_raises(value_table: ValueTable, layout: ValueTable) -> None:
    with pytest.raises(ValueError):
        parse_value_table(value_table_file(layout)[:-1], value_table)


@pytest.mark.parametrize("value_table", VALUE_DBSS_TABLES, ids=lambda value_table: value_table.file_name)
def test_the_emptied_file_has_no_rows(value_table: ValueTable) -> None:
    assert not value_table.is_live
    assert parse_value_table(_NO_ROWS, value_table) == []


@pytest.mark.parametrize("name", _OFFSET_FILES)
def test_an_offset_file_lists_key_offset_and_size(name: str) -> None:
    handler = value_offset_handlers()[name]
    handler.lang = "en"
    row = struct.pack("<HII" if name == _U16_KEYED else "<III", 2, 8, 21)

    records = handler.get_records(struct.pack("<I", 1) + row, _entry(name), {})

    assert list(records[0].values()) == [2, 8, 21]
    assert "0x00000008" in handler.render_records_page(records, 0, 1)


@pytest.mark.parametrize("name", _OFFSET_FILES)
def test_each_table_has_its_offset_file(name: str) -> None:
    assert name.replace("offset", "") in {value_table.file_name for value_table in VALUE_DBSS_TABLES}
