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
    case_id,
    header_count,
    run_case,
)

from _bss.boss_spawnlevel.parser import FILE_NAME as LEVEL_FILE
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
            "key", "level_count", "boss_spawn_cost", "boss_spawn_kill_count", "boss_max_spawn_count",
            "x", "y", "z", "range", "character_id", "boss_name",
            "boss_spawn_authority_count", "boss_spawn_authority", "authority_text",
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


def test_every_boss_has_levels_and_flags_of_0_or_1(spawn_result: HandlerResult) -> None:
    for r in spawn_result.records:
        assert r["level_count"], r["key"]
        assert set(r["boss_spawn_authority"]) <= {0, 1}, r["key"]


def _file(rows: list[bytes]) -> bytes:
    """A PABR file of `rows` and an empty string table."""
    body = b"PABR" + struct.pack("<I", len(rows)) + b"".join(rows)
    return body + struct.pack("<III", 0, len(body), 0)


@pytest.mark.parametrize("flag_count", [8, 9, 11])
def test_layout_3_reads_as_many_authority_flags_as_the_row_counts(flag_count: int) -> None:
    flags = [1, 0, 0, 0, 0, 0, 1] + [0] * (flag_count - 7)
    row = struct.pack("<III3fII", 4, 5, 1, 1.0, 2.0, 3.0, 500, flag_count) + bytes(flags)

    first, second = parse_boss_spawn_records(_file([row, row]))

    assert first == second
    assert (first["key"], first["boss_spawn_cost"], first["boss_spawn_kill_count"]) == (4, 5, 1)
    assert (first["x"], first["y"], first["z"], first["range"]) == (1.0, 2.0, 3.0, 500)
    assert (first["boss_spawn_authority_count"], first["boss_spawn_authority"]) == (flag_count, flags)
    assert first["boss_max_spawn_count"] is None


def test_layout_2_has_a_max_spawn_count_and_no_flags() -> None:
    (record,) = parse_boss_spawn_records(_file([struct.pack("<IIIB3fI", 3, 4, 1, 3, 1.0, 2.0, 3.0, 1000)]))

    assert (record["boss_max_spawn_count"], record["range"]) == (3, 1000)
    assert record["boss_spawn_authority"] is None


def test_layout_1_has_no_position() -> None:
    (record,) = parse_boss_spawn_records(_file([struct.pack("<IIIB", 1, 10, 1, 0)]))

    assert (record["key"], record["boss_spawn_cost"], record["boss_max_spawn_count"]) == (1, 10, 0)
    assert record["x"] is None and record["range"] is None


def test_client_1784_tries_the_flag_list_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 3: .*; Layout 2: .*; Layout 1: "):
        parse_boss_spawn_records(_file([b"\x00"]))
