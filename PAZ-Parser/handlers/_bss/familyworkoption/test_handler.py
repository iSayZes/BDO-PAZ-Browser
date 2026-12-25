"""The family work places, on the live file and on a small built one."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD
from tests.framework import HandlerCase, run_case
from tests.table_builders import counted_file, file_records, str16
from .parser import FILE_NAME


def _place(work_type: int, index: int, node: int, name: str) -> bytes:
    """A place with knowledge 3001 and one position."""
    head = struct.pack("<BHBI", work_type, index, 2 if node else 1, node) + str16(name) + struct.pack("<IB", 3001, 1)
    return head + counted_file([struct.pack("<fffI", 1.0, 2.0, 3.0, 0)]) + struct.pack("<II", 0, 0)


_OPTIONS = struct.pack("<IIHfIIBB", 1, 2, 3, 0.5, 4, 5, 6, 7) + counted_file([b"\x00\x01"]) + bytes(4 * 7 + 2 * 12 + 4)
_WORKS = counted_file([struct.pack("<B", work) + str16(name) + struct.pack("<II", 90, 0) for work, name in ((0, "A"), (1, "B"))])
_PLACES = counted_file([_place(0, 0, 0, "River")]) + counted_file([_place(1, 0, 1, "Velia"), _place(1, 1, 301, "Heidel")])
_CATEGORIES = counted_file([struct.pack("<B", 0) + str16("Both") + counted_file([b"\x00", b"\x01"])])
_BUILT = _OPTIONS + _WORKS + _PLACES + struct.pack("<I", 0) + _CATEGORIES
CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["category_name", "work_type_name", "place_name"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[],
)


@pytest.fixture(scope="module")
def records() -> list[dict]:
    return run_case(CASE).records


def test_every_place_has_a_category_a_name_and_a_position(records: list[dict]) -> None:
    assert records
    for record in records:
        assert record["category"] is not None
        assert record["place_name"] and record["knowledge_name"]
        assert record["position_count"] > 0


def test_the_places_of_a_work_count_up_from_0(records: list[dict]) -> None:
    for work_type in {record["work_type"] for record in records}:
        places = [record["place_index"] for record in records if record["work_type"] == work_type]
        assert places == list(range(len(places)))


def test_places_take_the_name_of_their_work_and_category() -> None:
    built = file_records(FILE_NAME, _BUILT)
    assert [(r["work_type_name_kr"], r["place_name_kr"], r["storage_node_key"]) for r in built] == [
        ("A", "River", 0),
        ("B", "Velia", 1),
        ("B", "Heidel", 301),
    ]
    assert {r["category_name_kr"] for r in built if "category_name_kr" in r} <= {"Both"}
    assert built[0]["positions"] == [[1.0, 2.0, 3.0]]


@pytest.mark.parametrize("data", [_BUILT[:-1], _BUILT + b"\x00"])
def test_a_file_of_another_length_gives_the_error_record(data: bytes) -> None:
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]
