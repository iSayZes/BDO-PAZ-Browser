"""Checks of the land siege tables in `siege_tables.py` that the shared cases in test_handler.py do not cover."""

from __future__ import annotations

import math
import struct

import pytest

from bdo_preview import set_handler_client
from _bss.worldmapgrid.parser import read_cells
from tests.fixtures import load_binary_fixture

from .handler import PabrValuesBssHandler
from .parser import PABR_VALUES_START, parse_value_rows, parse_value_table
from .siege_names import MINOR_SIEGE_TIER_NAMES, NO_TERRITORY, minor_siege_tier_text, territories_text, territory_text
from .siege_tables import SIEGE_TABLES


_TABLES = {value_table.file_name: value_table for value_table in SIEGE_TABLES}
_SIEGE_INFO = "siegeinfo.bss"
_VILLAGE_SIEGE_INFO = "villagesiegeinfo.bss"
_DAY_OPTION = "siegedayoption.bss"
_TERRITORY_OPTION = "siegeterritoryoptionstaticstatus.bss"
_OCCUPY_COLOR = "siegeoccupycolor.bss"
_MAP_COLOR_TABLES = (_SIEGE_INFO, _VILLAGE_SIEGE_INFO)
# The grid whose cells hold villagesiegeinfo.bss area numbers (worldmapgrid_bss.md).
_NODE_WAR_GRID = "worldmapsiegeregionforconquest.bss"
_WEEK_DAYS = ("sunday", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday")
# CppEnums.VillageSiegeType: Sunday 0 to Saturday 6, then _Count.
_DAY_COUNT = 7
# Where a territory option row's start_days values begin, one u32 each.
_DAYS_AT, _DAY_SIZE = 0x82, 4
# territoryinfo.bss keys past the LOC names, for the cell text checks.
_UNNAMED_TERRITORY = 9999
# A client of territory option Layout 2, whose layout the parser tries first.
_LAYOUT_2_CLIENT = 3482
# Fully opaque: the alpha byte of every siegeoccupycolor.bss colour.
_OPAQUE = "ff"


def _records(name: str) -> list[dict]:
    return parse_value_table(load_binary_fixture(name), _TABLES[name])


def test_every_map_color_is_unique_and_stored_twice() -> None:
    for name in _MAP_COLOR_TABLES:
        records = _records(name)
        colors = [record["map_color"] for record in records]
        assert colors and len(colors) == len(set(colors)), name
        assert all(record["map_color_dup"] == record["map_color"] for record in records), name


def test_only_the_siege_areas_have_a_territory() -> None:
    for record in _records(_SIEGE_INFO):
        assert (record["territory_key"] != NO_TERRITORY) == bool(record["is_siege"]), record


def test_no_territory_has_two_siege_areas() -> None:
    keys = [record["territory_key"] for record in _records(_SIEGE_INFO) if record["is_siege"]]
    assert keys and len(keys) == len(set(keys))


def test_no_node_region_belongs_to_two_areas() -> None:
    records = _records(_VILLAGE_SIEGE_INFO)
    keys = [key for record in records for key in record["region_keys"]]
    numbers = [record["area_number"] for record in records]
    assert keys and len(keys) == len(set(keys))
    assert len(numbers) == len(set(numbers))


def test_every_node_war_grid_value_is_an_area_number() -> None:
    numbers = {record["area_number"] for record in _records(_VILLAGE_SIEGE_INFO)}
    cells = read_cells(load_binary_fixture(_NODE_WAR_GRID), _NODE_WAR_GRID)
    assert set(cells) <= numbers


def _pabr(values: bytes, strings: tuple[str, ...] = ()) -> bytes:
    """A PABR file of `values` and a string table of `strings`."""
    entries = b"".join(struct.pack("<BI", 0, len(text)) + text.encode() for text in strings)
    return b"PABR" + values + struct.pack("<I", len(strings)) + entries + struct.pack("<II", PABR_VALUES_START + len(values), 0)


@pytest.mark.parametrize("has_text_no", [True, False], ids=["layout 2", "layout 1"])
def test_an_older_village_siege_file_names_its_areas(has_text_no: bool) -> None:
    """The live rows with an area name index before area_number (clients 805 to 2970) and a text_no after it (from 1276)."""
    rows = parse_value_rows(load_binary_fixture(_VILLAGE_SIEGE_INFO), _TABLES[_VILLAGE_SIEGE_INFO])
    area_size = struct.calcsize("<H")
    names = tuple(f"town {index}" for index in range(len(rows)))
    tail = struct.pack("<I", 0) if has_text_no else b""
    older_rows = [
        raw[:-area_size] + struct.pack("<I", index) + raw[-area_size:] + tail
        for index, raw in enumerate(bytes.fromhex(raw) for _, raw in rows)
    ]
    values = struct.pack("<I", len(rows)) + b"".join(older_rows)

    records = parse_value_table(_pabr(values, names), _TABLES[_VILLAGE_SIEGE_INFO])
    text_no = {"text_no": 0} if has_text_no else {}
    assert records == [
        {**record, "area_name_index": index, "area_name_kr": names[index], **text_no}
        for index, (record, _) in enumerate(rows)
    ]


@pytest.mark.parametrize("is_pabr", [True, False], ids=["layout 2", "layout 1"])
def test_an_older_siege_file_has_no_territory(is_pabr: bool) -> None:
    """The live rows without their territory key, in a PABR file (clients 805 to 1743) and bare (up to 794)."""
    rows = parse_value_rows(load_binary_fixture(_SIEGE_INFO), _TABLES[_SIEGE_INFO])
    key_size = struct.calcsize("<h")
    values = struct.pack("<I", len(rows)) + b"".join(bytes.fromhex(raw)[:-key_size] for _, raw in rows)

    records = parse_value_table(_pabr(values) if is_pabr else values, _TABLES[_SIEGE_INFO])
    assert records == [{key: value for key, value in record.items() if key != "territory_key"} for record, _ in rows]


def test_the_day_option_is_one_record_of_seven_day_lists() -> None:
    (record,) = _records(_DAY_OPTION)
    for day in _WEEK_DAYS:
        keys = record[f"{day}_territory_keys"]
        assert len(keys) == len(set(keys)), day
    assert any(record[f"{day}_territory_keys"] for day in _WEEK_DAYS)


def test_the_console_territory_is_one_of_the_pair() -> None:
    for record in _records(_TERRITORY_OPTION):
        assert record["console_territory_key"] in (record["territory_key_1"], record["territory_key_2"]), record


def test_every_battle_day_is_a_week_day() -> None:
    for record in _records(_TERRITORY_OPTION):
        assert record["start_days"], record
        assert all(0 <= day < _DAY_COUNT for day in record["start_days"]), record


def test_the_icon_positions_are_finite_and_on_the_panel() -> None:
    fields = ("territory_1_icon_x", "territory_1_icon_y", "territory_2_icon_x", "territory_2_icon_y")
    for record in _records(_TERRITORY_OPTION):
        assert all(math.isfinite(record[field]) and record[field] >= 0 for field in fields), record


def test_the_ap_limit_repeats_after_the_rate_block() -> None:
    for record in _records(_TERRITORY_OPTION):
        assert record["unknown_34"] == record["unknown_38"] == record["ap_limit"], record


def test_each_node_war_tier_has_one_row() -> None:
    """The node war menu looks up a row for every __eMinorSiegeTierType from Tier1 to Unlimited."""
    tiers = [record["minor_siege_tier"] for record in _records(_TERRITORY_OPTION)]
    assert sorted(tiers) == list(range(len(MINOR_SIEGE_TIER_NAMES)))


def test_a_layout_2_file_reads_without_the_tier() -> None:
    """The live rows without their last byte, the tier, read as Layout 2 (clients 3402 to 3483)."""
    rows = parse_value_rows(load_binary_fixture(_TERRITORY_OPTION), _TABLES[_TERRITORY_OPTION])
    values = struct.pack("<I", len(rows)) + b"".join(bytes.fromhex(raw)[:-1] for _, raw in rows)
    layout_2 = b"PABR" + values + struct.pack("<III", 0, PABR_VALUES_START + len(values), 0)

    expected = [{key: value for key, value in record.items() if key != "minor_siege_tier"} for record, _ in rows]
    assert parse_value_table(layout_2, _TABLES[_TERRITORY_OPTION]) == expected


def test_a_tier_shows_its_enum_name() -> None:
    assert minor_siege_tier_text(MINOR_SIEGE_TIER_NAMES.index("Unlimited")) == "Unlimited"
    assert minor_siege_tier_text(len(MINOR_SIEGE_TIER_NAMES)) == str(len(MINOR_SIEGE_TIER_NAMES))


def _last_cell(html: str) -> str:
    """The last cell of the first body row; the tier is the table's last column."""
    row = html.split("<tbody>", 1)[1].split("</tr>", 1)[0]
    return row.rsplit("<td", 1)[1]


def test_a_layout_2_record_shows_an_empty_tier_cell() -> None:
    handler = PabrValuesBssHandler(_TABLES[_TERRITORY_OPTION])
    handler.lang = "en"
    record = _records(_TERRITORY_OPTION)[0]
    layout_2_record = {key: value for key, value in record.items() if key != "minor_siege_tier"}

    tier_name = minor_siege_tier_text(record["minor_siege_tier"])
    assert _last_cell(handler.render_records_page([record], 0, 1)) == f' class="num">{tier_name}</td>'
    assert _last_cell(handler.render_records_page([layout_2_record], 0, 1)) == ' class="num">-</td>'


def test_a_layout_3_file_reads_after_the_client_layout_fails() -> None:
    """On a Layout 2 client the parser tries Layout 2 first, then falls back to Layout 3."""
    set_handler_client(_LAYOUT_2_CLIENT)
    assert all("minor_siege_tier" in record for record in _records(_TERRITORY_OPTION))


def test_a_file_no_layout_fits_names_both_layouts() -> None:
    data = load_binary_fixture(_TERRITORY_OPTION)
    table_start = struct.unpack_from("<I", data, len(data) - 8)[0]
    broken = data[:table_start] + b"\0" + data[table_start:-8] + struct.pack("<II", table_start + 1, 0)
    with pytest.raises(ValueError, match=r"fits no known layout \(.+; .+\)"):
        parse_value_table(broken, _TABLES[_TERRITORY_OPTION])


def test_the_occupy_colors_count_up_and_are_opaque() -> None:
    records = _records(_OCCUPY_COLOR)
    assert [record["index"] for record in records] == list(range(1, len(records) + 1))
    colors = [record["color"] for record in records]
    assert len(colors) == len(set(colors))
    assert all(color.split(" ")[-1] == _OPAQUE for color in colors)


def test_territory_cells_show_keys_without_names() -> None:
    assert territory_text(NO_TERRITORY) == "-"
    assert territory_text(_UNNAMED_TERRITORY) == str(_UNNAMED_TERRITORY)
    assert territories_text([_UNNAMED_TERRITORY]) == str(_UNNAMED_TERRITORY)
    assert territories_text([]) == ""


def test_the_day_option_shows_a_column_per_day() -> None:
    handler = PabrValuesBssHandler(_TABLES[_DAY_OPTION])
    handler.lang = "en"
    html = handler.render_records_page(_records(_DAY_OPTION), 0, 1)
    assert "Sunday" in html and "Saturday" in html


def test_the_territory_option_shows_the_named_limits() -> None:
    handler = PabrValuesBssHandler(_TABLES[_TERRITORY_OPTION])
    handler.lang = "en"
    names = {"territory_name_1": "Balenos", "territory_name_2": "Serendia", "console_territory_name": "Serendia"}
    record = {**_records(_TERRITORY_OPTION)[0], **names}
    html = handler.render_records_page([record], 0, 1)
    assert "AP Limit" in html and "Stamina Limit" in html and "Territory 1 Icon X" in html
    assert "Node War Tier" in html and MINOR_SIEGE_TIER_NAMES[record["minor_siege_tier"]] in html


def test_a_layout_1_territory_option_row_ends_after_the_days() -> None:
    """The live rows cut one byte after start_days (clients 2709 to 3293)."""
    rows = parse_value_rows(load_binary_fixture(_TERRITORY_OPTION), _TABLES[_TERRITORY_OPTION])
    cut_rows = [bytes.fromhex(raw)[: _DAYS_AT + _DAY_SIZE * len(record["start_days"]) + 1] for record, raw in rows]
    data = _pabr(struct.pack("<I", len(rows)) + b"".join(cut_rows))

    records = parse_value_table(data, _TABLES[_TERRITORY_OPTION])

    names = list(rows[0][0])
    kept = names[: names.index("unknown_start_days_00") + 1]
    assert records == [{name: record[name] for name in kept} for record, _ in rows]
