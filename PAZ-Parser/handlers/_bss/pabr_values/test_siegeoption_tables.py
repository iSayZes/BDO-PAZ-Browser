"""The tables of `siegeoption_tables.py`, read back from small built files: the live client ships none of them."""

from __future__ import annotations

import struct

import pytest

from tests.table_builders import pabr_file

from .handler import PabrValuesBssHandler
from .layout import ROW_INDEX_FIELD
from .parser import parse_value_table
from .siegeoption_names import cost_step_text, number_text, siege_object_type_text, vector_text
from .siegeoption_tables import SIEGE_OPTION_TABLES


_TABLES = {value_table.file_name: value_table for value_table in SIEGE_OPTION_TABLES}
_MERCENARY_COST = "siegemercenarycost.bss"
_MAX_COUNT = "siegeobjectmaxcount.bss"
_TERRITORY_POINT = "siegeterritorypoint.bss"
_NATION_SIEGE = "nationsiegeoptionstaticstatus.bss"
_TEAM_BATTLE = "guildteambattle.bss"

_COUNT_0 = struct.pack("<I", 0)
_CENTER, _SIZE, _ATTACK, _DEFENCE = (1.0, 2.0, 3.0), (4.0, 5.0, 6.0), (7.0, 8.0, 9.0), (10.0, 11.0, 12.0)
_ATTACK_2, _DEFENCE_2, _ATTACK_DOOR, _DEFENCE_DOOR = (13.0,) * 3, (14.0,) * 3, (15.0,) * 3, (16.0,) * 3
_BOX = struct.pack("<H7f", 2, *_CENTER, 90.0, *_SIZE)
_BATTLE_HEAD = struct.pack("<IIIqI", 65073, 65074, 65075, 5300, 1)
_BATTLE_ROW = _BOX + struct.pack("<8f", *_ATTACK, *_DEFENCE, 45.0, 135.0)
_BATTLE_ROW_1 = _BOX + struct.pack("<16f", *_ATTACK, *_ATTACK_2, *_DEFENCE, *_DEFENCE_2, 45.0, 46.0, 135.0, 136.0)
_BATTLE_ROW_4 = _BATTLE_ROW + struct.pack("<6f", *_ATTACK_DOOR, *_DEFENCE_DOOR)

_FILES = {
    (_MERCENARY_COST, 2): pabr_file(struct.pack("<IIIIfIf", 1, 39, 2, 1, 2.0, 240, 2.5)),
    (_MERCENARY_COST, 1): pabr_file(_COUNT_0 + bytes(4)),
    (_MAX_COUNT, 1): pabr_file(bytes([0, 0, 6])),
    (_TERRITORY_POINT, 2): pabr_file(struct.pack("<IHI", 1, 2, 500) + _COUNT_0 + struct.pack("<I3q", 300000, 18000, 18000, 7180)),
    (_TERRITORY_POINT, 1): pabr_file(_COUNT_0),
    (_NATION_SIEGE, 1): pabr_file(
        struct.pack("<4iHfIIIqIIH", 1, 5, 0, -1, 0, 10000.0, 700000, 300000, 1, 1, 10, 20, 10891)
    ),
    (_TEAM_BATTLE, 4): pabr_file(_BATTLE_HEAD + _BATTLE_ROW_4),
    (_TEAM_BATTLE, 3): pabr_file(_BATTLE_HEAD + _BATTLE_ROW),
    (_TEAM_BATTLE, 2): _BATTLE_HEAD + _BATTLE_ROW,
    (_TEAM_BATTLE, 1): _BATTLE_HEAD + _BATTLE_ROW_1,
}


def _records(name: str, layout: int) -> list[dict]:
    return parse_value_table(_FILES[name, layout], _TABLES[name])


def test_no_siege_option_table_is_live() -> None:
    assert not [value_table.file_name for value_table in SIEGE_OPTION_TABLES if value_table.is_live]


def test_a_cost_table_lists_its_steps() -> None:
    (record,) = _records(_MERCENARY_COST, 2)

    assert (record["cost_index"], record["costs"]) == (39, [[1, 2.0], [240, 2.5]])


def test_a_siege_object_type_is_the_position_of_its_count() -> None:
    assert [(record[ROW_INDEX_FIELD], record["max_count"]) for record in _records(_MAX_COUNT, 1)] == [(0, 0), (1, 0), (2, 6)]


def test_a_policy_point_row_reads_with_the_file_tail() -> None:
    (record,) = _records(_TERRITORY_POINT, 2)

    assert (record["territory_key"], record["siege_territory_policy_point"]) == (2, 500)
    assert (record["unknown_rows"], record["reduce_tax_rate"], record["vote_possible_time_end"]) == ([], 300000, 7180)


@pytest.mark.parametrize("name", (_MERCENARY_COST, _TERRITORY_POINT))
def test_the_oldest_layout_without_rows_is_valid(name: str) -> None:
    assert _records(name, 1) == []


def test_the_nation_siege_reads_its_one_record() -> None:
    (record,) = _records(_NATION_SIEGE, 1)

    assert (record["start_hour"], record["end_hour"], record["start_hour_minus_2"]) == (1, 5, -1)
    assert (record["nation_siege_add_hp"], record["reward_tax_rate_0"], record["revival_item_drop_key"]) == (
        10000.0, 700000, 10891,
    )


@pytest.mark.parametrize("layout", (1, 2, 3, 4))
def test_an_arena_reads_in_every_layout(layout: int) -> None:
    (record,) = _records(_TEAM_BATTLE, layout)

    assert (record["territory_key"], record["ringout_box_pos"], record["ringout_box_size"]) == (2, list(_CENTER), list(_SIZE))
    assert (record["attack_team_pos_1"], record["defence_team_pos_1"]) == (list(_ATTACK), list(_DEFENCE))
    assert (record["attack_team_angle_1"], record["defence_team_angle_1"]) == (45.0, 135.0)
    assert (record["attack_win_buff_skill_no"], record["ringout_time"]) == (65073, 5300)
    assert record.get("attack_team_pos_2") == (list(_ATTACK_2) if layout == 1 else None)
    assert record.get("defence_team_door_pos") == (list(_DEFENCE_DOOR) if layout == 4 else None)


def test_the_arena_cells_show_rounded_numbers() -> None:
    handler = PabrValuesBssHandler(_TABLES[_TEAM_BATTLE])
    handler.lang = "en"

    html = handler.render_records_page([{"ringout_box_pos": [1.0, 2.5, -3.126], "ringout_box_angle": 90.6999969}], 0, 1)

    assert "1, 2.5, -3.13" in html and "90.7<" in html


def test_the_cell_texts() -> None:
    assert number_text(-1130305.5) == "-1,130,305.5"
    assert vector_text([100.0, 0.25]) == "100, 0.25"
    assert cost_step_text([240, 2.0]) == "240: 2"
    assert (siege_object_type_text(11), siege_object_type_text(36)) == ("11 Cannon", "36")


@pytest.mark.parametrize(("name", "layout"), _FILES)
def test_a_truncated_file_raises(name: str, layout: int) -> None:
    with pytest.raises(ValueError):
        parse_value_table(_FILES[name, layout][:-1], _TABLES[name])


def test_a_max_count_file_whose_table_start_is_wrong_raises() -> None:
    with pytest.raises(ValueError, match="outside the file"):
        parse_value_table(_FILES[_MAX_COUNT, 1][:-8] + struct.pack("<II", 0xFFFF, 0), _TABLES[_MAX_COUNT])
