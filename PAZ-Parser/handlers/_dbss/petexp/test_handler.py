from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import (
    CaseInput,
    DeclaredCount,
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

from bdo_preview import set_handler_client
from _dbss.petexp.parser import LAYOUTS, ExpLayout, parse_petexp_records, parse_petexpoffset_records


_OFFSET_FILE = "petexpoffset.dbss"
_OFFSET_HEADER_SIZE = 4
_OFFSET_ROW_SIZE = 10
# Every payload holds 50 u64 thresholds, populated up to its max_level.
_LEVEL_CAPACITY = 50
_PAYLOAD_SIZE = 2 + 4 + _LEVEL_CAPACITY * 8


def _level_rows() -> DeclaredCount:
    """Level rows: the max_level each offset row's payload declares, summed."""

    def read(source: CaseInput) -> int:
        offsets = source.file(_OFFSET_FILE)
        data = source.file(None)
        (count,) = struct.unpack_from("<I", offsets, 0)
        total = 0
        for index in range(count):
            (data_offset,) = struct.unpack_from("<I", offsets, _OFFSET_HEADER_SIZE + index * _OFFSET_ROW_SIZE + 2)
            (max_level,) = struct.unpack_from("<I", data, data_offset + 2)
            total += max_level
        return total

    return read


PETEXP_CASE = HandlerCase(
    handler_name="petexp.dbss",
    data_file="petexp.dbss",
    companion_files={_OFFSET_FILE: _OFFSET_FILE},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path="gamecommondata/binary/petexp.dbss",
    tests=[
        SchemaTest(
            required_keys=[
                "exp_table_id",
                "prefix_exp_table_id",
                "offset_exp_table_id",
                "key_match",
                "max_level",
                "level",
                "required_exp",
                "data_offset",
                "data_size",
            ]
        ),
        DeclaredCountTest(declared=_level_rows()),
        # The key prefix, the payload key and the offset row key agree.
        RangeTest(col="key_match", min_val=True, max_val=True),
        RangeTest(col="max_level", min_val=1, max_val=_LEVEL_CAPACITY),
        RangeTest(col="level", min_val=1, max_val=_LEVEL_CAPACITY),
        # Populated thresholds are non-zero; unused slots are zero-filled.
        RangeTest(col="required_exp", min_val=1, max_val=2**64 - 1),
        TargetTest(col="exp_table_id", value=9, expected={"level": 1}),
        TargetTest(col="exp_table_id", value=1, expected={"level": 1}),
    ],
)

OFFSET_CASE = HandlerCase(
    handler_name="petexpoffset.dbss",
    data_file="petexpoffset.dbss",
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path="gamecommondata/binary/petexpoffset.dbss",
    tests=[
        SchemaTest(required_keys=["exp_table_id", "data_offset", "data_size", "record_start"]),
        DeclaredCountTest(declared=header_count()),
        RangeTest(col="data_size", min_val=_PAYLOAD_SIZE, max_val=_PAYLOAD_SIZE),
        TargetTest(col="exp_table_id", value=9, expected={"data_size": _PAYLOAD_SIZE}),
    ],
)


@pytest.fixture(scope="module")
def petexp_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_PETEXP_RESULT", None)
    if result is None:
        result = run_case(replace(PETEXP_CASE, tests=[]))
        request.module._PETEXP_RESULT = result
    return result


@pytest.fixture(scope="module")
def offset_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_OFFSET_RESULT", None)
    if result is None:
        result = run_case(replace(OFFSET_CASE, tests=[]))
        request.module._OFFSET_RESULT = result
    return result


@pytest.mark.parametrize("spec", PETEXP_CASE.tests, ids=case_id)
def test_petexp_dbss(spec: Any, petexp_result: HandlerResult) -> None:
    petexp_result.check(spec)


@pytest.mark.parametrize("spec", OFFSET_CASE.tests, ids=case_id)
def test_petexpoffset_dbss(spec: Any, offset_result: HandlerResult) -> None:
    offset_result.check(spec)


def _files(
    exp_table_id: int, level_exp: list[int], capacity: int, *, has_key_prefix: bool = True
) -> tuple[bytes, bytes]:
    """A one-table petexp.dbss with `capacity` level slots, and its offset table."""
    payload = struct.pack("<HI", exp_table_id, len(level_exp))
    payload += struct.pack(f"<{capacity}Q", *level_exp, *[0] * (capacity - len(level_exp)))
    header = struct.pack("<I", 1) + (struct.pack("<H", exp_table_id) if has_key_prefix else b"")
    offsets = struct.pack("<IHII", 1, exp_table_id, len(header), len(payload))
    return header + payload, offsets


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout {layout.number}")
def test_every_layout_is_read_back(layout: ExpLayout) -> None:
    data, offsets = _files(5, [100, 300], layout.level_capacity, has_key_prefix=layout.has_key_prefix)

    records = parse_petexp_records(data, offsets)

    assert [(r["exp_table_id"], r["level"], r["required_exp"]) for r in records] == [(5, 1, 100), (5, 2, 300)]
    assert all(r["data_size"] == layout.payload_size and r["key_match"] for r in records)
    assert {r["prefix_exp_table_id"] for r in records} == {5 if layout.has_key_prefix else None}
    assert [row["record_start"] for row in parse_petexpoffset_records(offsets)] == [4]
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_petexp_records(data + b"\x00", offsets)


def test_client_1784_tries_layout_2_first() -> None:
    set_handler_client(1784)

    with pytest.raises(ValueError, match=r"fits no known layout \(Layout 2: .*; Layout 3: "):
        parse_petexp_records(*_files(5, [100], 30))
