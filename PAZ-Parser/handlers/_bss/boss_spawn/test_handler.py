from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from bdo_preview import set_handler_client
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

from _bss.boss_spawnlevel.parser import FILE_NAME as LEVEL_FILE, parse_boss_spawnlevel_records
from .parser import FILE_NAME, parse_boss_spawn_records

_GIANT_MUDSTER_KEY = 3

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={LEVEL_FILE: LEVEL_FILE},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["boss_name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=[
            "key", "max_level", "x", "y", "z", "range", "character_id", "boss_name",
            "unknown_08", "unknown_1c", "unknown_20", "unknown_21", "unknown_26",
            "unknown_28", "unknown_29",
        ]),
        DeclaredCountTest(declared=header_count(offset=4)),
        TargetTest(col="key", value=_GIANT_MUDSTER_KEY, expected={"boss_name": "Giant Mudster"}),
    ],
)


@pytest.fixture(scope="module")
def spawn_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_boss_spawn_bss(spec: Any, spawn_result: HandlerResult) -> None:
    spawn_result.check(spec)


def test_max_level_matches_the_level_entries(spawn_result: HandlerResult) -> None:
    levels: dict[int, int] = {}
    for entry in parse_boss_spawnlevel_records(load_binary_fixture(LEVEL_FILE)):
        levels[entry["boss_key"]] = levels.get(entry["boss_key"], 0) + 1
    for r in spawn_result.records:
        assert levels.get(r["key"]) == r["max_level"]


def _layout_1_file(rows: list[bytes]) -> bytes:
    """A PABR file of 40-byte Layout 1 rows and an empty string table."""
    body = b"PABR" + struct.pack("<I", len(rows)) + b"".join(rows)
    return body + struct.pack("<III", 0, len(body), 0)


def _layout_1_row(key: int, spawn_range: int) -> bytes:
    return struct.pack("<III3fIIBB4xBx", key, 4, 1, 1.0, 2.0, 3.0, spawn_range, 8, 1, 1, 1)


def test_layout_1_rows_end_before_unknown_28() -> None:
    (record,) = parse_boss_spawn_records(_layout_1_file([_layout_1_row(4, 500)]))

    assert record["key"] == 4
    assert (record["x"], record["y"], record["z"]) == (1.0, 2.0, 3.0)
    assert record["range"] == 500
    assert record["unknown_26"] == 1
    assert record["unknown_28"] is None
    assert record["unknown_29"] is None


def test_client_1784_tries_layout_1_first() -> None:
    set_handler_client(1784)
    data = _layout_1_file([_layout_1_row(4, 500) + b"\x00"])

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 2: "):
        parse_boss_spawn_records(data)
