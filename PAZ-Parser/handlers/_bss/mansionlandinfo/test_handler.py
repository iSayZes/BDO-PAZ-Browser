from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.fixtures import load_binary_fixture
from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    SchemaTest,
    TargetTest,
    case_id,
    header_count,
    run_case,
)

from bdo_preview import set_handler_client
from _bss.houseinfo.parser import FILE_NAME as HOUSEINFO_FILE, parse_houseinfo
from _bss.mansionpartinfo.parser import parse_mansionpartinfo_records
from .parser import FILE_NAME, parse_mansionlandinfo_records


_MANSIONPARTINFO_FILE = "mansionpartinfo.bss"
# Blue Maned Lion's Manor: land 3814, building 3815; `_hidelOut` in the manor contract Lua.
_BLUE_MANED_LION_LAND = 3814
_BLUE_MANED_LION_BUILDING = 3815
_SECTOR_SCALE = 3


CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={_MANSIONPARTINFO_FILE: _MANSIONPARTINFO_FILE},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name", "region", "quest"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(
            required_keys=[
                "land_character_key",
                "building_character_key",
                "need_point",
                "region_key",
                "sector_start",
                "sector_end",
                "unknown_20",
                "unknown_2c",
                "condition_quest_chain_id",
                "condition_quest_id",
                "day_pay",
                "unknown_44",
                "unknown_48",
                "unknown_4c",
                "unknown_50",
                "unknown_51",
                "name",
                "region",
                "quest",
                "part_count",
            ],
        ),
        DeclaredCountTest(declared=header_count(offset=4)),
        TargetTest(
            col="land_character_key",
            value=_BLUE_MANED_LION_LAND,
            expected={
                "building_character_key": _BLUE_MANED_LION_BUILDING,
                "name": "Blue Maned Lion's Manor",
                "region": "Blue Maned Lion's Manor",
            },
        ),
    ],
)


@pytest.fixture(scope="module")
def mansionlandinfo_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_mansionlandinfo_bss(spec: Any, mansionlandinfo_result: HandlerResult) -> None:
    mansionlandinfo_result.check(spec)


def test_land_and_building_are_house_rows(mansionlandinfo_result: HandlerResult) -> None:
    house_keys = {house["character_key"] for house in parse_houseinfo(load_binary_fixture(HOUSEINFO_FILE)).houses}
    for record in mansionlandinfo_result.records:
        assert record["land_character_key"] in house_keys
        assert record["building_character_key"] in house_keys


def test_buildings_have_manor_parts(mansionlandinfo_result: HandlerResult) -> None:
    manors = {r["character_id"] for r in parse_mansionpartinfo_records(load_binary_fixture(_MANSIONPARTINFO_FILE))}
    assert {r["building_character_key"] for r in mansionlandinfo_result.records} <= manors
    assert all(r["part_count"] for r in mansionlandinfo_result.records)


def test_second_sector_box_is_the_first_times_three(mansionlandinfo_result: HandlerResult) -> None:
    for record in mansionlandinfo_result.records:
        assert record["unknown_20"] == [value * _SECTOR_SCALE for value in record["sector_start"]]
        assert record["unknown_2c"] == [value * _SECTOR_SCALE for value in record["sector_end"]]


def test_unlock_quest_has_a_title(mansionlandinfo_result: HandlerResult) -> None:
    """Each condition pair is a quest key with a LOC type 18 title."""
    for record in mansionlandinfo_result.records:
        prefix = f"{record['condition_quest_chain_id']}/{record['condition_quest_id']}"
        assert record["quest"].startswith(prefix + " "), record["quest"]


def _row_to_day_pay(key: str) -> bytes:
    """The Blue Maned Lion's Manor row up to day_pay, its two character keys of the struct code `key`."""
    return struct.pack(
        f"<{key}{key}HH3i3i3i3iHHq",
        _BLUE_MANED_LION_LAND, _BLUE_MANED_LION_BUILDING, 5, 1095,
        6, -1, -4, 8, 0, -2, 18, -3, -12, 24, 0, -6,
        2063, 8, 1_000_000,
    )


_LAYOUT_1_ROW = _row_to_day_pay("H")
_FULL_TAIL = struct.pack("<fffB3f", 1000.0, 600.0, 500.0, 3, 1.0, 2.0, 3.0)
_FULL_TAIL_VALUES = {"unknown_44": 1000, "unknown_48": 600, "unknown_4c": 500, "unknown_50": 3, "unknown_51": [1, 2, 3]}


def _pabr_file(rows: bytes, row_count: int) -> bytes:
    """`rows` in the PABR frame with an empty string table."""
    body = b"PABR" + struct.pack("<I", row_count) + rows
    return body + struct.pack("<III", 0, len(body), 0)


@pytest.mark.parametrize(
    ("key", "tail", "expected"),
    [
        ("H", b"", {"unknown_44": None, "unknown_48": None, "unknown_4c": None, "unknown_50": None, "unknown_51": None}),
        (
            "H",
            struct.pack("<ff", 1000.0, 500.0),
            {"unknown_44": 1000, "unknown_48": None, "unknown_4c": 500, "unknown_50": None, "unknown_51": None},
        ),
        (
            "H",
            struct.pack("<ffB", 1000.0, 500.0, 0),
            {"unknown_44": 1000, "unknown_48": None, "unknown_4c": 500, "unknown_50": 0, "unknown_51": None},
        ),
        ("H", _FULL_TAIL[:-12], {**_FULL_TAIL_VALUES, "unknown_51": None}),
        ("H", _FULL_TAIL, _FULL_TAIL_VALUES),
        ("I", _FULL_TAIL, _FULL_TAIL_VALUES),
    ],
    ids=["layout 1", "layout 2", "layout 3", "layout 4", "layout 5", "layout 6"],
)
def test_each_layout_reads_its_tail(key: str, tail: bytes, expected: dict) -> None:
    (record,) = parse_mansionlandinfo_records(_pabr_file(_row_to_day_pay(key) + tail, 1))

    assert record["land_character_key"] == _BLUE_MANED_LION_LAND
    assert record["building_character_key"] == _BLUE_MANED_LION_BUILDING
    assert (record["condition_quest_chain_id"], record["condition_quest_id"], record["day_pay"]) == (2063, 8, 1_000_000)
    assert {field: record[field] for field in expected} == expected


def test_client_1784_tries_layout_1_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 6: .*; Layout 5: .*; Layout 4: "):
        parse_mansionlandinfo_records(_pabr_file(_LAYOUT_1_ROW + b"\x00", 1))
