"""Checks of the tables in `instancefield_tables.py` on small built files: the live client ships none of them."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry
from _common.string_hash import ascii_key_hash

from .handler import PabrValuesBssHandler
from .instancefield_names import rotation_text
from .instancefield_tables import INSTANCE_FIELD_TABLES
from .layout import ValueTable
from .parser import parse_value_table
from .pvp_names import action_hash_text


_TABLES = {value_table.file_name: value_table for value_table in INSTANCE_FIELD_TABLES}
_RANK_COMMON = "instancefieldrank_commonoption.bss"
_ROTATION = "instancefieldrotationoption.bss"
_ROTATION_CONTENTS = "instancefieldrotation.bss"
_SAVAGE_OPTION = "instancesavagedefenceoption.bss"
_SAVAGE_ITEM = "savagedefenceitem.bss"
_DEATH_MATCH = "deathmatchoption.bss"
_START_HASH = ascii_key_hash("BS_DEATHMATCH_START")


def _pabr(values: bytes, *strings: str) -> bytes:
    raws = [text.encode("utf-16-le") for text in strings]
    table = struct.pack("<I", len(raws)) + b"".join(struct.pack("<BI", 1, len(raw)) + raw for raw in raws)
    return b"PABR" + values + table + struct.pack("<II", 4 + len(values), 0)


_TIMES = struct.pack("<7I", 10, 50, 1, 900, 5, 10, 60)
_START_ACTIONS = struct.pack("<3I", _START_HASH, 2, 3)
_TEAM_STARTS = struct.pack("<HHqq6f", 100, 200, 300, 400, 1, 2, 3, 4, 5, 6)
_FORCED_EXIT = struct.pack("<IIq", 6, 30, 600)
_OPTIONS_UP_TO_START = _TIMES + _START_ACTIONS + struct.pack("<4I", 4, 5, 300, 40) + _TEAM_STARTS
_ALL_OPTIONS = _OPTIONS_UP_TO_START + _FORCED_EXIT + struct.pack("<I", 2)

# (table, layout number, file). Files of one table are newest first.
_FILES: tuple[tuple[str, int, bytes], ...] = (
    (_RANK_COMMON, 1, _pabr(struct.pack("<BB3IB", 1, 26, 100, 80, 50, 5))),
    (_ROTATION, 2, _pabr(struct.pack("<BHH15I", 4, 9, 30, 1, 2, *[0] * 13))),
    (_ROTATION, 1, _pabr(struct.pack("<BHH", 4, 9, 30) + bytes(122))),
    (_ROTATION_CONTENTS, 2, _pabr(struct.pack("<IihhhIqIBB", 1, 5, -1, -1, -1, 16080, 10, 0, 0, 1), "")),
    (_ROTATION_CONTENTS, 1, _pabr(struct.pack("<IhIqI", 1, 3, 721003, 10, 0), "")),
    (_SAVAGE_OPTION, 2, _pabr(struct.pack("<IHHI", 56, 3430, 7, 0), "one\\ntwo")),
    (_SAVAGE_OPTION, 1, _pabr(struct.pack("<IHH", 56, 3430, 7))),
    (_SAVAGE_ITEM, 2, _pabr(struct.pack("<IIqIq", 2, 40, 1000, 41, 2000))),
    (_SAVAGE_ITEM, 1, struct.pack("<IIqIq", 2, 40, 1000, 41, 2000)),
    (_DEATH_MATCH, 7, _pabr(struct.pack("<IHH", 1, 0, 6) + _ALL_OPTIONS)),
    (_DEATH_MATCH, 6, _pabr(struct.pack("<IH", 1, 0) + _ALL_OPTIONS)),
    (_DEATH_MATCH, 5, _pabr(_ALL_OPTIONS)),
    (_DEATH_MATCH, 4, _pabr(_OPTIONS_UP_TO_START + _FORCED_EXIT)),
    (_DEATH_MATCH, 3, _pabr(_OPTIONS_UP_TO_START)),
    (_DEATH_MATCH, 2, _pabr(_TIMES + _START_ACTIONS + struct.pack("<3I", 4, 300, 40))),
    (_DEATH_MATCH, 1, _pabr(_TIMES + _START_ACTIONS)),
)
_EACH_FILE = pytest.mark.parametrize(
    ("name", "number", "data"), [pytest.param(*case, id=f"{case[0]}-layout-{case[1]}") for case in _FILES]
)


def _data(name: str, number: int) -> bytes:
    return next(data for file_name, layout, data in _FILES if (file_name, layout) == (name, number))


def _layout(name: str, number: int) -> ValueTable:
    """Layout N of a table. `ValueTable.layouts` lists them newest first."""
    layouts = _TABLES[name].layouts
    return layouts[len(layouts) - number]


def _html(name: str, data: bytes) -> str:
    handler = PabrValuesBssHandler(_TABLES[name])
    handler.lang = "en"
    entry = PazEntry("", f"gamecommondata/binary/{name}", 0, 0, 0, 0, 0)
    records = handler.get_records(data, entry, {})
    return handler.render_records_page(records, 0, len(records))


def test_every_layout_has_a_file() -> None:
    listed = [(name, number) for name, number, _ in _FILES]
    assert listed == [
        (table.file_name, number) for table in INSTANCE_FIELD_TABLES for number in range(len(table.layouts), 0, -1)
    ]


@_EACH_FILE
def test_a_file_reads_with_its_own_layout_only(name: str, number: int, data: bytes) -> None:
    layout = _layout(name, number)
    records = parse_value_table(data, _TABLES[name])
    assert records
    for record in records:
        assert {field.name for field in layout.fields} <= record.keys()
    fits = 0
    for other in _TABLES[name].layouts:
        try:
            parse_value_table(data, ValueTable(name, other.fields, other.rows, other.framing))
        except ValueError:
            continue
        fits += 1
    assert fits == 1


@_EACH_FILE
def test_every_layout_draws_a_table(name: str, number: int, data: bytes) -> None:
    assert "<table" in _html(name, data)


@_EACH_FILE
def test_a_cut_file_raises(name: str, number: int, data: bytes) -> None:
    with pytest.raises(ValueError):
        parse_value_table(data[:4] + data[5:], _TABLES[name])


def test_the_rotation_shows_the_slots_in_use() -> None:
    assert rotation_text([1, 2, 0, 0]) == "1, 2"
    assert rotation_text([1, 0, 2, 0]) == "1, 0, 2"
    assert rotation_text([0, 0]) == ""


def test_the_entry_message_is_shown_with_its_line_break() -> None:
    (record,) = parse_value_table(_data(_SAVAGE_OPTION, 2), _TABLES[_SAVAGE_OPTION])
    assert (record["limited_quest_group"], record["limited_quest_id"]) == (3430, 7)
    assert record["limited_quest_string_kr"] == "one\\ntwo"
    assert "one\ntwo" in _html(_SAVAGE_OPTION, _data(_SAVAGE_OPTION, 2))
    assert "one" not in _html(_SAVAGE_OPTION, _data(_SAVAGE_OPTION, 1))


def test_both_shop_framings_read_the_same_rows() -> None:
    newest, oldest = (parse_value_table(_data(_SAVAGE_ITEM, number), _TABLES[_SAVAGE_ITEM]) for number in (2, 1))
    assert newest == oldest == [{"item_key": 40, "price": 1000}, {"item_key": 41, "price": 2000}]


def test_the_death_match_shows_hashes_and_team_starts() -> None:
    html = _html(_DEATH_MATCH, _data(_DEATH_MATCH, 7))
    assert action_hash_text(_START_HASH) in html
    assert "4, 5, 6" in html
