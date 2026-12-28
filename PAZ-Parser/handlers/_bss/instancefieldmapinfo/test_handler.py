from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from bdo_preview import set_handler_client
from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    SchemaTest,
    TargetTest,
    UserLanguageTest,
    case_id,
    header_count,
    run_case,
)
from tests.table_builders import binary_entry

import _bss.instancefieldmapinfo.titles as titles
from _bss.instancefieldmapinfo.handler import InstanceFieldMapInfoBssHandler
from _bss.instancefieldmapinfo.parser import (
    LAYOUTS,
    RecordLayout,
    RecordPart,
    build_instance_field_title_index,
    parse_instancefieldmapinfo_records,
)
from _bss.stringtable.parser import GAME_SHEET, parse_sheet_key_hashes
from _common.lookup_index import IndexKind

_FILE = "instancefieldmapinfo.bss"
_STRINGTABLE_FILE = "stringtable.bss"

CASE = HandlerCase(
    handler_name=_FILE,
    data_file=_FILE,
    companion_files={_STRINGTABLE_FILE: _STRINGTABLE_FILE},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["title", "description"],
    internal_path=f"gamecommondata/binary/{_FILE}",
    lookup_indexes={IndexKind.INSTANCE_FIELD_NAME: {4001: "A1_001", 150: "Atoraxion_Desert"}},
    tests=[
        SchemaTest(required_keys=[
            "key", "title_key", "description_key", "title", "description",
            "x", "y", "z", "radius", "image_path", "image_region",
            "entry_item_key", "entry_item", "spawns", "spawn_count", "field_name",
            "max_user", "min_user", "max_team_count", "is_season_only",
            "is_show_name_when_camouflage", "restrict_territory_key", "restrict_territory",
        ]),
        DeclaredCountTest(declared=header_count(offset=4)),
        UserLanguageTest(fields=["title", "description"]),
        # The Magnus fields name themselves by GAME sheet keys after the field.
        TargetTest(col="key", value=4001, expected={
            "field_name": "A1_001",
            "title_key": "INSTANCEDUNGEONDATA_A1_001_NAME",
            "description_key": "INSTANCEDUNGEONDATA_A1_001_DESC",
        }),
        # Atoraxion's desert map takes its "Access Granted" item to enter.
        TargetTest(col="key", value=150, expected={"field_name": "Atoraxion_Desert", "entry_item_key": 65992}),
        TargetTest(col="key", value=101, expected={
            "title_key": "LUA_HORSERACING_MAP_STAGENAME00",
            "image_path": "ui_texture/combine/etc/combine_etc_horseracing.dds",
        }),
        # The Calpheon Oasis server is locked to territory 2, Calpheon.
        TargetTest(col="key", value=131, expected={
            "title_key": "LUA_PERSONAL_SERVER_CAL",
            "restrict_territory_key": 2,
        }),
    ],
)


@pytest.fixture(scope="module")
def map_info_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_MAP_INFO_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._MAP_INFO_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_instancefieldmapinfo_bss(spec: Any, map_info_result: HandlerResult) -> None:
    map_info_result.check(spec)


def test_keys_are_unique(map_info_result: HandlerResult) -> None:
    keys = [r["key"] for r in map_info_result.records]
    assert len(keys) == len(set(keys))


def test_image_region_sits_with_an_image(map_info_result: HandlerResult) -> None:
    for r in map_info_result.records:
        assert any(r["image_region"]) == bool(r["image_path"]), r["key"]


def test_min_participants_fit_under_the_max(map_info_result: HandlerResult) -> None:
    for r in map_info_result.records:
        assert 1 <= r["min_user"] <= r["max_user"], r["key"]


def test_spawn_tail_follows_the_spawns(map_info_result: HandlerResult) -> None:
    for r in map_info_result.records:
        has_tail = r["unknown_spawn_f32"] is not None
        assert has_tail == bool(r["spawns"]), r["key"]


def test_title_index_holds_each_title_key_hash(map_info_result: HandlerResult) -> None:
    source = map_info_result.source
    stringtable = source.file(_STRINGTABLE_FILE)
    hashes = parse_sheet_key_hashes(stringtable, [GAME_SHEET])[GAME_SHEET]
    index = build_instance_field_title_index(source.file(None), stringtable)
    expected = {
        r["key"]: hashes[r["title_key"]] for r in map_info_result.records if r["title_key"] in hashes
    }
    assert index == expected
    assert index


@pytest.mark.parametrize(
    ("title", "name", "expected"),
    [
        ("The Magnus: The Great Single Path", "A1_001", "The Magnus: The Great Single Path (A1_001)"),
        ("", "A1_001", "A1_001"),
        ("Scarlet Thread", "", "Scarlet Thread"),
        ("", "", ""),
    ],
)
def test_instance_field_label(monkeypatch: pytest.MonkeyPatch, title: str, name: str, expected: str) -> None:
    monkeypatch.setattr(titles, "instance_field_title", lambda key: title)
    monkeypatch.setattr(titles, "instance_field_name", lambda key: name)
    assert titles.instance_field_label(4001) == expected


_TITLE = "INSTANCEDUNGEONDATA_A1_001_NAME"
_NO_TERRITORY = 0xFFFF
# What each optional part adds to a record.
_PART_BYTES = {
    RecordPart.DESCRIPTION: struct.pack("<I", 0),
    RecordPart.SEASON_ONLY: b"\x01",
    RecordPart.MIN_USER: struct.pack("<I", 2),
    RecordPart.IMAGE: struct.pack("<I4H", 0, 0, 0, 1, 1),
    RecordPart.ENTER_CAMERA: struct.pack("<I", 0),
    RecordPart.ENTER_REPLAY: bytes(102),
    RecordPart.CAMOUFLAGE_NAME: b"\x01",
    RecordPart.TERRITORY: struct.pack("<H", _NO_TERRITORY),
    RecordPart.EXCHANGE_ITEM: struct.pack("<IQ", 66012, 1),
    RecordPart.UNKNOWN_A0: bytes(8),
    RecordPart.ENTRY_ITEM: struct.pack("<IQ", 65992, 1),
    RecordPart.LIMIT_TIME: struct.pack("<II", 3600, 0),
    RecordPart.HASHES: struct.pack("<II", 1, 0xABCD),
    RecordPart.SPAWNS: struct.pack("<I3ffI", 1, 1, 2, 3, 200, 10),
}


def _file(layout: RecordLayout, extra: bytes = b"") -> bytes:
    """A PABR file with one record of `layout` titled `_TITLE` (string 1)."""
    head = struct.pack("<HII4fI", 150, 40, 2, 0, 0, 0, 0, 1)
    parts = b"".join(raw for part, raw in _PART_BYTES.items() if part in layout.parts)
    records = b"PABR" + struct.pack("<I", 1) + head + parts + extra
    title = _TITLE.encode("ascii")
    strings = struct.pack("<IBI", 2, 0, 0) + struct.pack("<BI", 0, len(title)) + title
    return records + strings + struct.pack("<II", len(records), 0)


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout_{layout.number}")
def test_a_layout_reads_its_own_fields(layout: RecordLayout) -> None:
    (record,) = parse_instancefieldmapinfo_records(_file(layout))

    def value(part: RecordPart, stored: object) -> object:
        return stored if part in layout.parts else None

    assert (record["key"], record["title_key"]) == (150, _TITLE)
    assert record["min_user"] == value(RecordPart.MIN_USER, 2)
    assert record["is_season_only"] is value(RecordPart.SEASON_ONLY, True)
    assert record["is_show_name_when_camouflage"] is value(RecordPart.CAMOUFLAGE_NAME, True)
    assert record["exchange_item_key"] == value(RecordPart.EXCHANGE_ITEM, 66012)
    assert (record["entry_item_key"], record["entry_item_count"]) == (
        value(RecordPart.ENTRY_ITEM, 65992), value(RecordPart.ENTRY_ITEM, 1),
    )
    assert record["unknown_hashes"] == value(RecordPart.HASHES, [0xABCD])
    assert record["spawns"] == value(RecordPart.SPAWNS, [[1.0, 2.0, 3.0]])


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout_{layout.number}")
def test_handler_draws_a_file_of_every_layout(layout: RecordLayout) -> None:
    handler = InstanceFieldMapInfoBssHandler()
    records = handler.get_records(_file(layout), binary_entry(_FILE), {})

    assert _TITLE in handler.render_records_page(records, 0, 10)


def test_client_1784_tries_its_layout_first() -> None:
    set_handler_client(1784)
    layout_9 = next(layout for layout in LAYOUTS if layout.number == 9)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 9: .*; Layout 12: "):
        parse_instancefieldmapinfo_records(_file(layout_9, b"\x00"))
