from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    TargetTest,
    case_id,
    header_count,
    run_case,
)

from bdo_models import PazEntry

from _dbss.worldmapmonster.handler import WorldMapMonsterHandler
from _dbss.worldmapmonster.parser import (
    MANAGER_FILE_NAME,
    OFFSET_FILE_NAME,
    build_worldmap_marker_icon_index,
    parse_worldmapmonster_manager_records,
    parse_worldmapmonster_records,
)


_BOSS_DIR = "ui_texture/combine/etc/worldmapboss"
_BASILISK_DEN = 36
_BASILISK_DEN_HUNTING_GROUND = 35
_GOBLIN = 1
# A Black Shrine boss: its unknown_ref is 0, which is no hunting ground.
_BIHYUNG = 197

# The live client ships worldmapmonster.dbss under its client 3537 name, in
# Layout 3 without worldmapmonsteroffset.dbss.
MARKER_CASE = HandlerCase(
    handler_name=MANAGER_FILE_NAME,
    data_file=MANAGER_FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name", "label", "detail", "hunting_ground"],
    internal_path=f"gamecommondata/binary/{MANAGER_FILE_NAME}",
    tests=[
        SchemaTest(
            required_keys=[
                "key",
                "line1_kr",
                "line2_kr",
                "name_kr",
                "pos_x",
                "pos_y",
                "pos_z",
                "icon_path",
                "condition",
                "unknown_ref",
                "unknown_flag",
                "unknown_condition_05",
                "unknown_kind",
                "unknown_end",
                "name",
                "label",
                "detail",
                "hunting_ground_key",
                "hunting_ground",
            ],
        ),
        DeclaredCountTest(declared=header_count(offset=0)),
        RangeTest(col="unknown_flag", min_val=0, max_val=1),
        TargetTest(
            col="key",
            value=_BASILISK_DEN,
            expected={
                "name_kr": "바실리스크 소굴",
                "name": "Basilisk Den",
                "icon_path": f"{_BOSS_DIR}/worldmapmonster_36.dds",
                "hunting_ground_key": _BASILISK_DEN_HUNTING_GROUND,
                "hunting_ground": "Lv. 57 Basilisk Den",
            },
        ),
        TargetTest(
            col="key",
            value=_BIHYUNG,
            expected={"hunting_ground_key": None, "hunting_ground": ""},
        ),
        # Level-range zones repeat their label on the second line, and store
        # -1 for the hunting ground.
        TargetTest(
            col="key",
            value=_GOBLIN,
            expected={
                "name": "Goblin",
                "label": "Lv. 12-15",
                "detail": "",
                "hunting_ground_key": None,
                "hunting_ground": "",
            },
        ),
    ],
)


@pytest.fixture(scope="module")
def marker_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_MARKER_RESULT", None)
    if result is None:
        result = run_case(replace(MARKER_CASE, tests=[]))
        request.module._MARKER_RESULT = result
    return result


@pytest.mark.parametrize("spec", MARKER_CASE.tests, ids=case_id)
def test_worldmapmonsterstaticstatusmanager_bss(spec: Any, marker_result: HandlerResult) -> None:
    marker_result.check(spec)


def test_every_marker_has_a_name(marker_result: HandlerResult) -> None:
    for record in marker_result.records:
        assert record["name_kr"], record["key"]


def test_marker_icon_index_matches_the_icon_column(marker_result: HandlerResult) -> None:
    """IndexKind.WORLDMAP_MARKER_ICON is this table's icons by key, without the empty ones."""
    index = build_worldmap_marker_icon_index(marker_result.source.data)

    assert index == {r["key"]: r["icon_path"] for r in marker_result.records if r["icon_path"]}


def _str16(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le")


# A zero u32 and one quest, (4100, 2). Every record of the checked clients has a count of 0.
_FEVER_QUESTS = struct.pack("<IIHH", 0, 1, 4100, 2)


def _marker_text(icon: str) -> bytes:
    """line1_kr, line2_kr, name_kr, position, icon and an empty condition."""
    return (
        _str16("Lv 1") + _str16("Lv 1") + _str16("이름") + struct.pack("<3f", 1.0, 2.0, 3.0)
        + struct.pack("<Q", len(icon)) + icon.encode("ascii") + _str16("")
    )


def test_layout_3_reads_the_records_back_to_back() -> None:
    record = struct.pack("<H", 7) + _marker_text("Combine/A.dds") + struct.pack("<iBBBI", 35, 1, 0, 0, 0)
    (marker,) = parse_worldmapmonster_manager_records(struct.pack("<I", 1) + record)

    assert (marker["key"], marker["name_kr"], marker["unknown_ref"], marker["unknown_kind"]) == (7, "이름", 35, 0)
    assert build_worldmap_marker_icon_index(struct.pack("<I", 1) + record) == {7: "ui_texture/combine/a.dds"}


def test_layout_2_reads_the_records_through_the_offset_file() -> None:
    marker = struct.pack("<H", 7) + _marker_text("Combine/A.dds") + _FEVER_QUESTS + struct.pack("<iBBx", 35, 0, 1)
    data = struct.pack("<I", 1) + struct.pack("<H", 7) + marker
    offset_data = struct.pack("<I", 1) + struct.pack("<HII", 7, 6, len(marker))
    (record,) = parse_worldmapmonster_records(data, offset_data)

    assert (record["key"], record["name_kr"], record["unknown_ref"], record["unknown_flag"]) == (7, "이름", 35, 1)
    assert record["fever_quests"] == [(4100, 2)]
    assert build_worldmap_marker_icon_index(data, offset_data) == {7: "ui_texture/combine/a.dds"}


def _layout_1_files() -> tuple[bytes, bytes]:
    """A client 1784 style marker file and its offset file with one marker, key 7."""
    marker = (
        struct.pack("<H", 7) + _str16("Lv 1") + _str16("이름") + struct.pack("<3f", 1.0, 2.0, 3.0)
        + struct.pack("<Q", len("Combine/A.dds")) + b"Combine/A.dds" + _str16("") + _FEVER_QUESTS
    )
    data = struct.pack("<I", 1) + struct.pack("<H", 7) + marker
    offset_data = struct.pack("<I", 1) + struct.pack("<HII", 7, 6, len(marker))
    return data, offset_data


def test_layout_1_reads_one_label_line_and_no_tail() -> None:
    """Client 1784 records: line1_kr, name_kr, position, icon, condition and fever quests only."""
    data, offset_data = _layout_1_files()
    (record,) = parse_worldmapmonster_records(data, offset_data)

    assert (record["key"], record["line1_kr"], record["name_kr"]) == (7, "Lv 1", "이름")
    assert record["fever_quests"] == [(4100, 2)]
    assert "line2_kr" not in record
    assert "unknown_kind" not in record
    assert build_worldmap_marker_icon_index(data, offset_data) == {7: "ui_texture/combine/a.dds"}


def test_a_layout_1_marker_has_no_detail_or_hunting_ground() -> None:
    data, offset_data = _layout_1_files()
    entry = PazEntry(
        archive_name="",
        internal_path="gamecommondata/binary/worldmapmonster.dbss",
        offset=0,
        compressed_size=0,
        uncompressed_size=0,
        compression_type=0,
        encryption_type=0,
    )
    (record,) = WorldMapMonsterHandler().get_records(data, entry, {OFFSET_FILE_NAME: offset_data})

    assert (record["detail"], record["hunting_ground_key"], record["hunting_ground"]) == ("", None, "")
