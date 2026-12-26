from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import (
    CaseInput,
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    SchemaTest,
    TargetTest,
    case_id,
    run_case,
)

from _dbss.itemcouponreward.parser import COUPON_TYPES, FILE_NAME, OFFSET_FILE, parse_itemcouponreward_counts


_WORD_SIZE = 4


def _word_count(source: CaseInput) -> int:
    """One row per u32 of the file."""
    return len(source.file(None)) // _WORD_SIZE


def _case(file_name: str, first_field: str) -> HandlerCase:
    return HandlerCase(
        handler_name=file_name,
        data_file=file_name,
        companion_files={},
        loc_file=None,
        uses_loc=False,
        loc_fields=[],
        internal_path=f"gamecommondata/binary/{file_name}",
        tests=[
            SchemaTest(required_keys=["offset", "field", "value"]),
            DeclaredCountTest(declared=_word_count),
            TargetTest(col="field", value=first_field, expected=[{"offset": 0}]),
        ],
    )


CASE = _case(FILE_NAME, "row_count_territory_supply")
OFFSET_CASE = _case(OFFSET_FILE, "block_count")


@pytest.fixture(scope="module")
def results() -> dict[str, HandlerResult]:
    return {case.handler_name: run_case(replace(case, tests=[])) for case in (CASE, OFFSET_CASE)}


@pytest.mark.parametrize(
    ("file_name", "spec"),
    [
        pytest.param(case.handler_name, spec, id=f"{case.handler_name}-{case_id(spec)}")
        for case in (CASE, OFFSET_CASE)
        for spec in case.tests
    ],
)
def test_itemcouponreward(file_name: str, spec: Any, results: dict[str, HandlerResult]) -> None:
    results[file_name].check(spec)


def _counts(*values: int) -> bytes:
    return struct.pack(f"<{len(values)}I", *values)


def test_the_counts_are_named_after_their_coupon_type() -> None:
    row_counts = [f"row_count_{coupon_type}" for coupon_type in COUPON_TYPES]
    assert [r["field"] for r in parse_itemcouponreward_counts(_counts(0, 0, 0, 0), FILE_NAME)] == row_counts
    assert [r["field"] for r in parse_itemcouponreward_counts(_counts(4, 0, 0, 0, 0), FILE_NAME)] == [
        "block_count", *row_counts,
    ]


@pytest.mark.parametrize("data", [_counts(0, 1, 0, 0), _counts(3, 0, 0, 0, 0), _counts(4, 0, 0, 2, 0)])
def test_a_block_with_rows_or_another_block_count_raises(data: bytes) -> None:
    with pytest.raises(ValueError, match="not 4 empty blocks"):
        parse_itemcouponreward_counts(data, FILE_NAME)


def test_another_size_raises() -> None:
    with pytest.raises(ValueError, match="6 bytes"):
        parse_itemcouponreward_counts(bytes(6), FILE_NAME)
