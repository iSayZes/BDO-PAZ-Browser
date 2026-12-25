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
from tests.offset_rows import index_key, offset_row_problems

from _common.pabr_offset import parse_bare_offset_rows
from .parser import FILE_NAME, OFFSET_FILE, parse_fieldboss_records


_GARMOTH = 23120
_COUNT_OFFSET = 0
# Layout 3, Layout 2 and Layout 1.
_ROW_FORMATS = ("<IBI12xB15x", "<HBH12xB15x", "<HBH12xB13x")


def _row(character_id: int, row_format: str = _ROW_FORMATS[0]) -> bytes:
    return struct.pack(row_format, character_id, 1, character_id, 1)


CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=["key", "character_id", "unknown_02", "unknown_11", "name", "title"]),
        DeclaredCountTest(declared=header_count(offset=_COUNT_OFFSET)),
        TargetTest(col="character_id", value=_GARMOTH, expected={"name": "Garmoth"}),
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
        SchemaTest(required_keys=["character_id", "offset", "size"]),
        DeclaredCountTest(declared=header_count(offset=_COUNT_OFFSET)),
        TargetTest(col="character_id", value=_GARMOTH, expected={"character_id": _GARMOTH}),
    ],
)


@pytest.fixture(scope="module")
def field_boss_result(request: Any) -> HandlerResult:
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
def test_fieldboss_dbss(spec: Any, field_boss_result: HandlerResult) -> None:
    field_boss_result.check(spec)


@pytest.mark.parametrize("spec", OFFSET_CASE.tests, ids=case_id)
def test_fieldbossoffset_dbss(spec: Any, offset_result: HandlerResult) -> None:
    offset_result.check(spec)


def test_key_repeats_the_character_id(field_boss_result: HandlerResult) -> None:
    for r in field_boss_result.records:
        assert r["key"] == r["character_id"]


def test_character_ids_are_unique(field_boss_result: HandlerResult) -> None:
    ids = [r["character_id"] for r in field_boss_result.records]
    assert len(ids) == len(set(ids))


def test_every_offset_row_points_past_its_key() -> None:
    offset_data = load_binary_fixture(OFFSET_FILE)
    key = index_key(offset_data)
    problems = offset_row_problems(load_binary_fixture(FILE_NAME), parse_bare_offset_rows(offset_data), key, lead=key.size)
    assert not problems, problems


@pytest.mark.parametrize("row_format", _ROW_FORMATS, ids=["layout 3", "layout 2", "layout 1"])
def test_every_layout_reads_the_same_row(row_format: str) -> None:
    assert parse_fieldboss_records(struct.pack("<I", 1) + _row(_GARMOTH, row_format)) == [
        {"key": _GARMOTH, "character_id": _GARMOTH, "unknown_02": 1, "unknown_11": 1},
    ]


def test_a_short_file_raises() -> None:
    with pytest.raises(ValueError):
        parse_fieldboss_records(struct.pack("<I", 2) + _row(_GARMOTH))


def test_client_1784_tries_layout_1_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 1: .*; Layout 3: .*; Layout 2: "):
        parse_fieldboss_records(struct.pack("<I", 1) + _row(_GARMOTH, _ROW_FORMATS[-1]) + b"\x00")
