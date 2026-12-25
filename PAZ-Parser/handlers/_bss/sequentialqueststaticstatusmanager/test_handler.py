"""The sequential quest table, on the live file and on a small built one."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD
from tests.framework import HandlerCase, run_case
from tests.table_builders import counted_file, file_records, pabr_file
from .parser import FILE_NAME, parse_sequentialquests


_ROWS = ((1, 4), (2, 5))
_BUILT = pabr_file(counted_file([struct.pack("<IH", *row) for row in _ROWS]))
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


def test_the_keys_count_up_from_1() -> None:
    keys = [record["key"] for record in run_case(CASE).records]
    assert keys and keys == list(range(1, len(keys) + 1))


def test_rows_read_in_file_order() -> None:
    assert [tuple(record.values()) for record in parse_sequentialquests(_BUILT)] == list(_ROWS)


@pytest.mark.parametrize("data", [_BUILT[:-1], b"\x01"])
def test_a_file_of_another_length_gives_the_error_record(data: bytes) -> None:
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]
