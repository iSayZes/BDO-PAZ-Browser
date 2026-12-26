"""The battle royale, fuel insertion and other tables emptied or dropped before the live client, from built files."""

from __future__ import annotations

import struct

import pytest

from tests.value_table_files import BUILT_ROWS, value_table_file

from bdo_models import PazEntry
from bdo_preview import set_handler_client
from .battleroyale_names import day_time_text
from .battleroyale_tables import BATTLE_ROYALE_TABLES
from .character_position import character_position_text
from .fuelinsert_tables import FUEL_INSERT_TABLES
from .handler import PabrValuesBssHandler
from .layout import RowCount, ValueTable
from .parser import parse_value_table
from .tables import VALUE_TABLES


_BY_NAME = {value_table.file_name: value_table for value_table in VALUE_TABLES}
_PLUNDER_GAME = _BY_NAME["plundergamestaticstatus.bss"]
_TABLES = (*BATTLE_ROYALE_TABLES, *FUEL_INSERT_TABLES, _PLUNDER_GAME)
_LAYOUTS = [
    pytest.param(value_table, layout, id=f"{value_table.file_name}-{layout.clients[0].first}")
    for value_table in _TABLES
    for layout in value_table.layouts
]
_COUNTED = [value_table for value_table in _TABLES if value_table.rows is RowCount.COUNTED]
# PABR, a count of 0, no strings, table_start 0x08, zero.
_NO_ROWS = b"PABR" + bytes(8) + struct.pack("<II", 8, 0)


def _render(value_table: ValueTable, data: bytes) -> tuple[list[dict], str]:
    handler = PabrValuesBssHandler(value_table)
    handler.lang = "en"
    entry = PazEntry("", f"gamecommondata/binary/{value_table.file_name}", 0, 0, 0, 0, 0)
    records = handler.get_records(data, entry, {})
    return records, handler.render_records_page(records, 0, len(records))


@pytest.mark.parametrize(("value_table", "layout"), _LAYOUTS)
def test_each_layout_reads_its_own_file(value_table: ValueTable, layout: ValueTable) -> None:
    set_handler_client(layout.clients[0].first)

    records, html = _render(value_table, value_table_file(layout))

    assert len(records) == (BUILT_ROWS if layout.rows is RowCount.COUNTED else 1)
    names = {field.name for field in layout.fields}
    missing = {field.name for field in value_table.fields} - names
    for record in records:
        assert names <= set(record) and not missing & set(record)
    assert html.count("<tr") == len(records) + 1


@pytest.mark.parametrize(("value_table", "layout"), _LAYOUTS)
def test_a_truncated_file_raises(value_table: ValueTable, layout: ValueTable) -> None:
    with pytest.raises(ValueError):
        parse_value_table(value_table_file(layout)[:-1], value_table)


@pytest.mark.parametrize("value_table", _COUNTED, ids=lambda value_table: value_table.file_name)
def test_the_emptied_file_has_no_rows(value_table: ValueTable) -> None:
    set_handler_client(value_table.clients[0].last)
    assert parse_value_table(_NO_ROWS, value_table) == []


@pytest.mark.parametrize("value_table", _TABLES, ids=lambda value_table: value_table.file_name)
def test_no_table_is_in_the_live_client(value_table: ValueTable) -> None:
    assert not value_table.is_live


def test_the_effect_switches_show_their_names() -> None:
    value_table = _BY_NAME["battleroyalecheeringeffectswitch.bss"]
    records, html = _render(value_table, value_table_file(value_table, strings=("x", "BattleRoyal_Armor_1")))
    assert records[0]["effect_switch_names"] == ["BattleRoyal_Armor_1"]
    assert "BattleRoyal_Armor_1" in html


def test_an_opening_time_shows_its_day() -> None:
    assert day_time_text([0, 0, 31]) == "Sunday: 0 - 31"


def test_a_placed_character_shows_its_key_and_position() -> None:
    assert character_position_text([28194, 1.0, 2.0, 3.0]).startswith("28194")
    assert character_position_text([28194, 1.0, 2.0, 3.0]).endswith(": 1, 2, 3")
