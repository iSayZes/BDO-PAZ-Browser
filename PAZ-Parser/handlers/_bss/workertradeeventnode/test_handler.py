"""The trade events of each node in the three layouts, on small built files."""

from __future__ import annotations

import struct
from collections.abc import Sequence

import pytest

from _bss.workertradeevent.parser import FILE_NAME as EVENT_FILE
from _common.row_table import ERROR_FIELD
from tests.table_builders import (
    binary_entry,
    counted_file,
    file_html,
    file_records,
    pabr_file,
    registered_handler,
    str16,
)
from .parser import FILE_NAME, parse_workertradeeventnode_records


_NODES = ((47, (68, 69, 70)), (1101, (5,)))
_EVENT_TEXT = "\ub3c4\uc801"


def _rows(count_format: str) -> bytes:
    def row(key: int, events: Sequence[int]) -> bytes:
        return struct.pack(f"<I{count_format}", key, len(events)) + struct.pack(f"<{len(events)}III", *events, 0, key)

    return counted_file([row(key, events) for key, events in _NODES])


_LAYOUT_3 = pabr_file(_rows("Q"))
_LAYOUT_2 = _rows("Q")
_LAYOUT_1 = _rows("I")
_EVENT_DATA = counted_file([struct.pack("<III4q", 5, 1, 0, 0, 0, 0, 0) + str16(_EVENT_TEXT) + struct.pack("<I", 5)])


@pytest.mark.parametrize("data", [_LAYOUT_3, _LAYOUT_2, _LAYOUT_1], ids=["Layout 3", "Layout 2", "Layout 1"])
def test_every_layout_reads_the_same_rows(data: bytes) -> None:
    assert parse_workertradeeventnode_records(data) == [
        {"waypoint_key": key, "event_keys": list(events), "unknown_event_keys_00": 0, "waypoint_key_dup": key}
        for key, events in _NODES
    ]


def test_an_event_shows_its_key_and_text() -> None:
    (event_path,) = registered_handler(FILE_NAME).companions(binary_entry(FILE_NAME))
    records = file_records(FILE_NAME, _LAYOUT_3, {EVENT_FILE: _EVENT_DATA})

    assert event_path == f"gamecommondata/binary/{EVENT_FILE}"
    assert [record["events"] for record in records] == [["68", "69", "70"], [f"5 {_EVENT_TEXT}"]]
    assert "2 nodes with trade events" in file_html(FILE_NAME, records)


@pytest.mark.parametrize("data", [_LAYOUT_3[:-1], _LAYOUT_2[:-1], _LAYOUT_1[:-1], b""])
def test_a_cut_file_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_workertradeeventnode_records(data)
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]
