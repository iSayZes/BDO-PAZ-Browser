"""The Shadow Arena and crew match tables, read from files built here: the live client ships none of them."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry
from bdo_preview import set_handler_client
from _common.lookup_index import IndexKind, init_index
from _common.string_hash import ascii_key_hash
from .handler import PabrValuesBssHandler
from .layout import ROW_INDEX_FIELD, Framing, RowCount, ValueField, ValueTable
from .parser import parse_value_table
from .shadowarena_names import action_text, float_list_text, float_text
from .shadowarena_tables import SHADOW_ARENA_TABLES


_U32 = struct.Struct("<I")
_TABLES = {value_table.file_name: value_table for value_table in SHADOW_ARENA_TABLES}
_PROFICIENCY = "shadowarenaproficiencyoption.bss"
_CHARACTER_PATHS = "sa_characterfilepath.bss"
_GAME_OPTION = "shadowarenagameoption.bss"
_CREW_MATCH = "crewmatchoption.bss"
_CHAMPION_MATCH = "shadowareanchampionmatchoption.bss"
_TUTORIAL_FLOW = "shadowarenatutorialflowoption.dbss"
_SELF_REVIVE = "team_self_revive_tomb_time"
# The stored self-revive time: a u32 on client 1622, an f32 on client 1649.
_SELF_REVIVE_SECONDS = 2
_ROWS = 2
_LIST_ENTRIES = 1
_LAYOUTS = [
    pytest.param(value_table, layout, id=f"{value_table.file_name}-{layout.clients[0].first}")
    for value_table in SHADOW_ARENA_TABLES
    for layout in value_table.layouts
]


def _field_bytes(field: ValueField, value: int) -> bytes:
    """`value` in every number of a field. A counted list gets one entry."""
    entry_values = len(struct.unpack("<" + field.fmt, bytes(struct.calcsize("<" + field.fmt))))
    entry = struct.pack("<" + field.fmt, *[value] * entry_values)
    if field.is_counted_list:
        return _U32.pack(_LIST_ENTRIES) + entry * _LIST_ENTRIES
    return entry * (field.fixed_count or 1)


def _file(value_table: ValueTable, values: dict[str, int] | None = None, strings: tuple[str, ...] = ("a", "b")) -> bytes:
    """A file of `value_table` with every value 1, or its value in `values`."""
    row = b"".join(_field_bytes(field, (values or {}).get(field.name, 1)) for field in value_table.fields)
    body = _U32.pack(_ROWS) + row * _ROWS if value_table.rows is RowCount.COUNTED else row
    if value_table.framing is Framing.BARE:
        return body
    table = _U32.pack(len(strings)) + b"".join(
        b"\x01" + _U32.pack(len(text) * 2) + text.encode("utf-16-le") for text in strings
    )
    head = b"PABR" + body
    return head + table + _U32.pack(len(head)) + _U32.pack(0)


def _render(value_table: ValueTable, data: bytes) -> tuple[list[dict], str]:
    handler = PabrValuesBssHandler(value_table)
    handler.lang = "en"
    entry = PazEntry("", f"gamecommondata/binary/{value_table.file_name}", 0, 0, 0, 0, 0)
    records = handler.get_records(data, entry, {})
    return records, handler.render_records_page(records, 0, len(records))


@pytest.mark.parametrize(("value_table", "layout"), _LAYOUTS)
def test_each_layout_reads_its_own_file(value_table: ValueTable, layout: ValueTable) -> None:
    set_handler_client(layout.clients[0].first)

    records, html = _render(value_table, _file(layout))

    assert len(records) == (_ROWS if layout.rows is RowCount.COUNTED else 1)
    names = {field.name for field in layout.fields}
    missing = {field.name for field in value_table.fields} - names
    for record in records:
        assert names <= set(record) and not missing & set(record)
    assert html.count("<tr") == len(records) + 1


@pytest.mark.parametrize(("value_table", "layout"), _LAYOUTS)
def test_a_truncated_file_raises(value_table: ValueTable, layout: ValueTable) -> None:
    # Two bytes: the 17-byte tutorial file less one is the 16-byte file of its older layout.
    with pytest.raises(ValueError):
        parse_value_table(_file(layout)[:-2], value_table)


@pytest.mark.parametrize("value_table", SHADOW_ARENA_TABLES, ids=lambda value_table: value_table.file_name)
def test_no_table_is_in_the_live_client(value_table: ValueTable) -> None:
    assert not value_table.is_live


def test_the_client_picks_the_number_type_of_the_self_revive_time() -> None:
    f32_layout, u32_layout = (
        next(layout for layout in _TABLES[_PROFICIENCY].layouts if layout.clients[0].covers(client)) for client in (1649, 1622)
    )
    values = {_SELF_REVIVE: _SELF_REVIVE_SECONDS}
    for client, layout in ((1649, f32_layout), (1622, u32_layout)):
        set_handler_client(client)
        (record,) = parse_value_table(_file(layout, values), _TABLES[_PROFICIENCY])
        assert record[_SELF_REVIVE] == _SELF_REVIVE_SECONDS, client


def test_the_character_paths_come_from_the_string_table() -> None:
    value_table = _TABLES[_CHARACTER_PATHS]
    records, html = _render(value_table, _file(value_table, {"big_slot_icon_ref": 0}, ("Big_Slot.dds", "Other.dds")))

    assert ROW_INDEX_FIELD not in records[0]
    assert (records[0]["big_slot_icon"], records[0]["small_slot_icon"]) == ("Big_Slot.dds", "Other.dds")
    assert "Big_Slot.dds" in html


def test_the_actions_show_the_sheet_names() -> None:
    values = {
        "game_start_action_hash": ascii_key_hash("WAIT_2"),
        "revival_action_hash": ascii_key_hash("DIE_JUMP"),
    }
    _records, html = _render(_TABLES[_GAME_OPTION], _file(_TABLES[_GAME_OPTION], values))
    assert "WAIT_2" in html and "DIE_JUMP" in html


def test_an_unnamed_action_shows_its_hash() -> None:
    assert action_text(0x1234) == "0x00001234"
    assert action_text(0) == "-"


def test_the_crew_match_rewards_hold_an_item_and_a_count() -> None:
    (record,) = parse_value_table(_file(_TABLES[_CREW_MATCH]), _TABLES[_CREW_MATCH])
    assert record["winner_rewards"] == record["loser_rewards"] == [[1, 1]]


def test_the_champion_match_names_its_instance_field() -> None:
    init_index(IndexKind.INSTANCE_FIELD_NAME, {1: "Shadow_Ser_Main"})
    try:
        (record,), html = _render(
            _TABLES[_CHAMPION_MATCH], _file(_TABLES[_CHAMPION_MATCH], {"tier_point_bonus_rate": 1_000_000})
        )
    finally:
        init_index(IndexKind.INSTANCE_FIELD_NAME, None)

    assert record["instance_field_name"] == "Shadow_Ser_Main"
    assert "Shadow_Ser_Main" in html and "100%" in html


def test_an_unset_instance_field_shows_no_key() -> None:
    (record,), html = _render(_TABLES[_CHAMPION_MATCH], _file(_TABLES[_CHAMPION_MATCH], {"instance_field_map_key": 0xFFFF}))

    assert record["instance_field_map_key"] == 0xFFFF
    assert "65535" not in html


def test_the_tutorial_times_keep_the_file_order() -> None:
    # The click delay is the last value of the file, the second time of the sheet.
    data = struct.pack("<B3q", 53, 700, 1800, 900)

    assert parse_value_table(data, _TABLES[_TUTORIAL_FLOW]) == [
        {"tutorial_class_type": 53, "tuto_text_delay": 700, "tuto_forced_exit_time": 1800, "tuto_click_delay": 900}
    ]


def test_class_type_101_is_no_class() -> None:
    (record,), html = _render(_TABLES[_TUTORIAL_FLOW], struct.pack("<B3q", 101, 0, 0, 0))

    assert (record["tutorial_class_type"], record["class_name"]) == (101, "")
    assert "101" not in html


def test_floats_lose_the_noise_of_their_binary_form() -> None:
    (stored,) = struct.unpack("<f", struct.pack("<f", 0.8))
    assert float_text(stored) == "0.8"
    assert float_list_text([stored, 1.0]) == "0.8, 1"
