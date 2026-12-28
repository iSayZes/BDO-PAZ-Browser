"""Checks of the ocean siege tables in `oceansiege_tables.py` that the shared cases in test_handler.py do not cover."""

from __future__ import annotations

from _bss.worldmapgrid.kinds import NONE_VALUE
from _bss.worldmapgrid.parser import read_cells
from tests.fixtures import load_binary_fixture
from tests.table_builders import counted_file, file_html, pabr_file

from .handler import PabrValuesBssHandler
from .oceansiege_names import siege_day_name, siege_days_text
from .oceansiege_tables import OCEAN_SIEGE_TABLES
from .parser import parse_value_rows, parse_value_table


_TABLES = {value_table.file_name: value_table for value_table in OCEAN_SIEGE_TABLES}
_INFO = "oceansiegeinfo.bss"
_TERRITORY_OPTION = "oceansiegeterritoryoption.bss"
# The grid whose cells hold oceansiegeinfo.bss area numbers, 255 outside the areas (worldmapgrid_bss.md).
_OCEAN_GRID = "worldmapoceansiegeregionforconquest.bss"
# CppEnums.VillageSiegeType: Sunday 0 to Saturday 6, then _Count.
_DAY_COUNT = 7
# A u16 territory key.
_KEY_SIZE = 2


def _records(name: str) -> list[dict]:
    return parse_value_table(load_binary_fixture(name), _TABLES[name])


def test_every_map_color_is_unique() -> None:
    colors = [record["map_color"] for record in _records(_INFO)]
    assert colors and len(colors) == len(set(colors))


def test_each_map_color_is_stored_twice() -> None:
    for record in _records(_INFO):
        assert record["map_color_dup"] == record["map_color"], record


def test_each_area_number_is_unique() -> None:
    numbers = [record["area_number"] for record in _records(_INFO)]
    assert len(numbers) == len(set(numbers))


def test_every_blue_battlefield_grid_value_is_an_area_number() -> None:
    numbers = {record["area_number"] for record in _records(_INFO)}
    cells = read_cells(load_binary_fixture(_OCEAN_GRID), _OCEAN_GRID)
    assert set(cells) - {NONE_VALUE} <= numbers


def test_no_island_belongs_to_two_areas() -> None:
    keys = [key for record in _records(_INFO) for key in record["region_keys"]]
    assert keys and len(keys) == len(set(keys))


def test_the_console_territory_is_one_of_the_pair() -> None:
    # getConsoleTerritoryKeyRaw() is compared with getTerritoryKey1Raw() and
    # getTerritoryKey2Raw() (panel_window_villagesiegemenu_all_1.luac).
    for record in _records(_TERRITORY_OPTION):
        assert record["console_territory_key"] in (record["territory_key_1"], record["territory_key_2"]), record


def test_every_battle_day_is_a_week_day() -> None:
    for record in _records(_TERRITORY_OPTION):
        assert record["start_days"], record
        assert all(0 <= day < _DAY_COUNT for day in record["start_days"]), record


def test_battle_days_read_as_day_names() -> None:
    assert siege_days_text([0, 5]) == "Sunday, Friday"
    assert siege_day_name(_DAY_COUNT) == str(_DAY_COUNT)


def test_the_territory_option_cells_show_names_and_days() -> None:
    handler = PabrValuesBssHandler(_TABLES[_TERRITORY_OPTION])
    handler.lang = "en"
    names = {"territory_name_1": "Balenos", "territory_name_2": "Calpheon", "console_territory_name": "Balenos"}
    record = {**_records(_TERRITORY_OPTION)[0], **names}
    html = handler.render_records_page([record], 0, 1)
    assert "Sunday" in html and "Max Participants (Friday)" in html


def test_an_older_territory_option_row_has_one_territory_key() -> None:
    """The live rows without the second and the console key (clients 3125 to 3335, Layout 1)."""
    rows = parse_value_rows(load_binary_fixture(_TERRITORY_OPTION), _TABLES[_TERRITORY_OPTION])
    keys = ("territory_key_2", "console_territory_key")
    raws = [bytes.fromhex(raw) for _, raw in rows]
    data = pabr_file(counted_file([raw[:_KEY_SIZE] + raw[_KEY_SIZE * 3 :] for raw in raws]))

    records = parse_value_table(data, _TABLES[_TERRITORY_OPTION])

    assert records == [{name: value for name, value in record.items() if name not in keys} for record, _ in rows]
    assert ">-</td>" in file_html(_TERRITORY_OPTION, records)
