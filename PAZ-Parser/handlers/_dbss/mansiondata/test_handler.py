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
from tests.offset_rows import index_key, offset_row_problems

from .parser import FILE_NAME, OFFSET_FILE, parse_mansiondata_records, parse_mansiondataoffset_rows


_STARSPUN_CHANDELIER = 4398

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=["character_key", "character_key_dup", "unknown_04", "unknown_05", "name"]),
        DeclaredCountTest(declared=header_count(offset=0)),
        TargetTest(col="character_key", value=_STARSPUN_CHANDELIER, expected={"name": "[Manor] Starspun Chandelier"}),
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
        SchemaTest(required_keys=["character_key", "data_offset", "data_size"]),
        DeclaredCountTest(declared=header_count(offset=0)),
        TargetTest(
            col="character_key",
            value=_STARSPUN_CHANDELIER,
            expected={"character_key": _STARSPUN_CHANDELIER},
        ),
    ],
)


@pytest.fixture(scope="module")
def mansion_result(request: Any) -> HandlerResult:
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
def test_mansiondata_dbss(spec: Any, mansion_result: HandlerResult) -> None:
    mansion_result.check(spec)


@pytest.mark.parametrize("spec", OFFSET_CASE.tests, ids=case_id)
def test_mansiondataoffset_dbss(spec: Any, offset_result: HandlerResult) -> None:
    offset_result.check(spec)


def test_each_row_repeats_its_key(mansion_result: HandlerResult) -> None:
    assert all(r["character_key"] == r["character_key_dup"] for r in mansion_result.records)


def test_offset_rows_point_at_their_rows() -> None:
    """The index points past the key, at its copy."""
    offset_data = load_binary_fixture(OFFSET_FILE)
    key = index_key(offset_data)
    problems = offset_row_problems(load_binary_fixture(FILE_NAME), parse_mansiondataoffset_rows(offset_data), key, lead=key.size)
    assert not problems, problems


@pytest.mark.parametrize("key", ["I", "H"], ids=["layout 2", "layout 1"])
def test_both_key_widths_read_the_same_row(key: str) -> None:
    row = struct.pack(f"<2{key}BB", _STARSPUN_CHANDELIER, _STARSPUN_CHANDELIER, 1, 2)
    assert parse_mansiondata_records(struct.pack("<I", 1) + row) == [
        {
            "character_key": _STARSPUN_CHANDELIER,
            "character_key_dup": _STARSPUN_CHANDELIER,
            "unknown_04": 1,
            "unknown_05": 2,
        }
    ]
