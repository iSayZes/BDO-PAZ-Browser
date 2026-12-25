from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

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

from tests.table_builders import pabr_file

from .parser import FILE_NAME, parse_bossmonsterhpsync_records

_GARMOTH = 23120

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=[
            "key", "character_id", "name", "min_x", "min_z", "max_x", "max_z",
            "unknown_14", "unknown_16",
        ]),
        DeclaredCountTest(declared=header_count(offset=4)),
        TargetTest(col="character_id", value=_GARMOTH, expected={"name": "Garmoth"}),
    ],
)


@pytest.fixture(scope="module")
def hp_sync_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_bossmonsterhpsyncstaticstatus_bss(spec: Any, hp_sync_result: HandlerResult) -> None:
    hp_sync_result.check(spec)


def test_sector_boxes_are_ordered(hp_sync_result: HandlerResult) -> None:
    for r in hp_sync_result.records:
        assert r["min_x"] <= r["max_x"] and r["min_z"] <= r["max_z"]


@pytest.mark.parametrize("key", ["I", "H"], ids=["layout 2", "layout 1"])
def test_both_key_widths_read_the_same_rows(key: str) -> None:
    rows = b"".join(struct.pack(f"<H{key}4iHI", number, _GARMOTH, -3, -27, -1, -25, 30, 300) for number in (1, 2))
    records = parse_bossmonsterhpsync_records(pabr_file(struct.pack("<I", 2) + rows))
    expected = [_GARMOTH, -3, -27, -1, -25, 30, 300]
    assert [list(record.values()) for record in records] == [[1, *expected], [2, *expected]]
