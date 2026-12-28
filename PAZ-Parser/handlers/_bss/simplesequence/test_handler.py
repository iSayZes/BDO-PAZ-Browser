from __future__ import annotations

import struct
from collections import defaultdict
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
    fixed_rows,
    header_count,
    run_case,
)

from .parser import FILE_NAME


_COUNT_SIZE = 4
_ROW_SIZE = 13
# The copies follow the two u16 of the key.
_COPIES_AT = 4
# Group 1, row 1.
_FIRST_KEY = 0x00010001

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=False,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=["key", "group_key", "row_number", "unknown_0c"]),
        DeclaredCountTest(declared=header_count(offset=0)),
        DeclaredCountTest(declared=fixed_rows(_ROW_SIZE, header_size=_COUNT_SIZE)),
        TargetTest(col="key", value=_FIRST_KEY, expected={"group_key": 1, "row_number": 1}),
    ],
)


@pytest.fixture(scope="module")
def sequence_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_simplesequence_bss(spec: Any, sequence_result: HandlerResult) -> None:
    sequence_result.check(spec)


def test_the_halves_repeat_in_both_orders(sequence_result: HandlerResult) -> None:
    """The parser skips the four copies, so they are read from the file."""
    data = sequence_result.source.file(None)
    for index, record in enumerate(sequence_result.records):
        row, group = record["row_number"], record["group_key"]
        copies = struct.unpack_from("<4H", data, _COUNT_SIZE + index * _ROW_SIZE + _COPIES_AT)
        assert copies == (row, group, group, row), index


def test_a_group_numbers_its_rows_from_one(sequence_result: HandlerResult) -> None:
    rows: dict[int, list[int]] = defaultdict(list)
    for record in sequence_result.records:
        rows[record["group_key"]].append(record["row_number"])
    gaps = {group: sorted(found) for group, found in rows.items() if sorted(found) != list(range(1, len(found) + 1))}
    assert not gaps, gaps
