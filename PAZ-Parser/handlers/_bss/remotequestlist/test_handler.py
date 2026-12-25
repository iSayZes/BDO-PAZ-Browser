"""The remote quest list, on the live file and on a small built one."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD
from tests.framework import HandlerCase, run_case
from tests.table_builders import counted_file, file_records, pabr_file
from .parser import FILE_NAME, parse_remotequestlist


_BUILT = pabr_file(counted_file([struct.pack("<HH", 2324, 931), struct.pack("<HH", 400, 100)]))
CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["title"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[],
)


def test_every_quest_is_listed_once_and_has_a_title() -> None:
    records = run_case(CASE).records
    assert records
    assert len({record["packed_quest_id"] for record in records}) == len(records)
    assert all(record["title"] for record in records)


def test_rows_read_in_file_order() -> None:
    quests = [(record["quest_chain_id"], record["quest_id"]) for record in parse_remotequestlist(_BUILT)]
    assert quests == [(2324, 931), (400, 100)]


@pytest.mark.parametrize("data", [_BUILT[:-1], b"\x01"])
def test_a_file_of_another_length_gives_the_error_record(data: bytes) -> None:
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]
