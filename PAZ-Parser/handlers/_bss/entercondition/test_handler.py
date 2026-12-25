"""The entry conditions, on the live file and on a small built one."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD
from tests.framework import HandlerCase, run_case
from tests.table_builders import counted_file, file_records, pabr_file
from .parser import FILE_NAME, parse_entercondition


_CONDITIONS = counted_file([struct.pack("<III", 0, 7, 0), struct.pack("<III", 20, 8, 1)])
_LEVELS = counted_file([struct.pack("<iBII2I", level, 0, 12, 2, 20, 0) for level in (-1, 0)])
_BUILT = pabr_file(_CONDITIONS + struct.pack("<I", 1) + _LEVELS, ["checkA(1);checkB(2)", "checkC(3)"])
CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file=None,
    uses_loc=False,
    loc_fields=[],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[],
)


def test_every_condition_key_of_a_level_has_a_script() -> None:
    records = run_case(CASE).records
    assert records
    for record in records:
        assert [condition["key"] for condition in record["conditions"]] == record["condition_keys"]
        assert all(call.startswith("check") for call in record["condition_calls"])


def test_the_levels_of_a_group_count_up_from_minus_1() -> None:
    records = run_case(CASE).records
    for group in {record["group"] for record in records}:
        levels = [record["level"] for record in records if record["group"] == group]
        assert levels == list(range(-1, len(levels) - 1))


def test_a_level_lists_its_condition_calls_in_key_order() -> None:
    first, second = file_records(FILE_NAME, _BUILT)
    assert (first["level"], second["level"]) == (-1, 0)
    assert first["condition_keys"] == [20, 0]
    assert first["condition_calls"] == ["checkC(3)", "checkA(1)", "checkB(2)"]


def test_a_file_with_bytes_after_the_levels_raises() -> None:
    data = pabr_file(_CONDITIONS + struct.pack("<I", 1) + _LEVELS + b"\x00", ["a", "b"])
    with pytest.raises(ValueError, match="the levels end at"):
        parse_entercondition(data)
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]
