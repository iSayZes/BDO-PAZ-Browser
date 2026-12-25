"""The swap scenes per class, on the live file and on a small built one."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD
from tests.framework import HandlerCase, run_case
from tests.table_builders import counted_file, file_records, pabr_file, str8
from .parser import FILE_NAME, parse_swapcharactersequence


_CLASSES = ((0, "a/Warrior_From.XML", "a/Warrior_To.XML"), (32, "a/Seraph_From.XML", "a/Seraph_To.XML"))
_BUILT = str8("a/Prepare.XML") + counted_file(
    [struct.pack("<B", class_type) + str8(start) + str8(stop) for class_type, start, stop in _CLASSES]
)
CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["class_name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[],
)


def test_every_class_has_a_name_and_two_scenes() -> None:
    records = run_case(CASE).records
    assert records
    assert len({record["class_type"] for record in records}) == len(records)
    for record in records:
        assert not record["class_name"].isdigit()
        assert "_From_" in record["from_sequence"] and "_To_" in record["to_sequence"]


def test_each_record_holds_the_prepare_scene_of_the_file() -> None:
    records = parse_swapcharactersequence(_BUILT)
    assert [(r["class_type"], r["from_sequence"], r["to_sequence"]) for r in records] == list(_CLASSES)
    assert {record["prepare_sequence"] for record in records} == {"a/Prepare.XML"}


@pytest.mark.parametrize("data", [_BUILT[:-1], _BUILT + b"\x00", pabr_file(b"")])
def test_a_file_of_another_length_gives_the_error_record(data: bytes) -> None:
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]
