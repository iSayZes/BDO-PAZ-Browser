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
    UserLanguageTest,
    case_id,
    header_count,
    run_case,
)

from .parser import (
    FILE_NAME,
    OFFSET_FILE,
    parse_employeeclientspawn_records,
    parse_employeeclientspawnoffset_records,
)


# Row size -> the struct format of its character key and index, in Layout 2 and Layout 1.
_KEYS_BY_ROW_SIZE = {24: "<II", 20: "<HH"}
# Epheria Sailboat: one sailor position, index 0, in the EmployeeShipSpawnPosition_Table sheet of client 1784.
_EPHERIA_SAILBOAT = 31001

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["character_name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=[
            "character_key", "index", "spawn_position_x", "spawn_position_y", "spawn_position_z",
            "spawn_direction", "character_name",
        ]),
        DeclaredCountTest(declared=header_count(offset=0)),
        TargetTest(col="character_key", value=_EPHERIA_SAILBOAT, expected={"index": 0}),
        UserLanguageTest(fields=["character_name"]),
    ],
)

OFFSET_CASE = HandlerCase(
    handler_name=OFFSET_FILE,
    data_file=OFFSET_FILE,
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{OFFSET_FILE}",
    tests=[
        SchemaTest(required_keys=["character_key", "index", "data_offset", "data_size"]),
        DeclaredCountTest(declared=header_count(offset=0)),
        TargetTest(col="character_key", value=_EPHERIA_SAILBOAT, expected={"index": 0}),
    ],
)


@pytest.fixture(scope="module")
def spawn_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.fixture(scope="module")
def offset_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_OFFSET_RESULT", None)
    if result is None:
        result = run_case(replace(OFFSET_CASE, tests=[]))
        request.module._OFFSET_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_employeeclientspawn_dbss(spec: Any, spawn_result: HandlerResult) -> None:
    spawn_result.check(spec)


@pytest.mark.parametrize("spec", OFFSET_CASE.tests, ids=case_id)
def test_employeeclientspawnoffset_dbss(spec: Any, offset_result: HandlerResult) -> None:
    offset_result.check(spec)


def test_rows_are_unique_per_ship_and_index(spawn_result: HandlerResult) -> None:
    keys = [(r["character_key"], r["index"]) for r in spawn_result.records]
    assert len(keys) == len(set(keys))


def test_offset_rows_point_at_their_rows() -> None:
    """Each index row points at the row with its character key and index, and the rows tile the file."""
    data = load_binary_fixture(FILE_NAME)
    rows = parse_employeeclientspawnoffset_records(load_binary_fixture(OFFSET_FILE))
    row_end = 4
    for row in sorted(rows, key=lambda row: row["data_offset"]):
        assert row["data_offset"] == row_end, row
        keys = struct.unpack_from(_KEYS_BY_ROW_SIZE[row["data_size"]], data, row["data_offset"])
        assert keys == (row["character_key"], row["index"]), row
        row_end = row["data_offset"] + row["data_size"]
    assert row_end == len(data)


@pytest.mark.parametrize("key", ["I", "H"], ids=["layout 2", "layout 1"])
def test_both_key_widths_read_the_same_row(key: str) -> None:
    rows = struct.pack("<I", 1) + struct.pack(f"<2{key}4f", _EPHERIA_SAILBOAT, 3, 300.0, 700.0, -1000.0, 330.0)
    (record,) = parse_employeeclientspawn_records(rows)
    assert (record["character_key"], record["index"]) == (_EPHERIA_SAILBOAT, 3)
    assert (record["spawn_position_x"], record["spawn_direction"]) == (300.0, 330.0)

    offsets = struct.pack("<I", 1) + struct.pack(f"<2{key}II", _EPHERIA_SAILBOAT, 3, 4, 24)
    assert parse_employeeclientspawnoffset_records(offsets) == [
        {"character_key": _EPHERIA_SAILBOAT, "index": 3, "data_offset": 4, "data_size": 24}
    ]
