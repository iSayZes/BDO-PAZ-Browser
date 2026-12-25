"""The auto quest table in its three layouts, on small built files."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD
from tests.table_builders import counted_file, file_html, file_records, pabr_file
from .parser import FILE_NAME, parse_autoquest_records


_QUESTS = ((21001, 1, 0), (650, 2, 1), (658, 8, 2))
_KEY_ROWS = [struct.pack("<HHB", *quest) for quest in _QUESTS]
_FULL_ROWS = [row + bytes(16) for row in _KEY_ROWS]
_NEWEST = pabr_file(counted_file(_FULL_ROWS))
_BARE = counted_file(_FULL_ROWS)
_SHORT = counted_file(_KEY_ROWS)


@pytest.mark.parametrize(
    ("data", "unknown"),
    [(_NEWEST, "00" * 16), (_BARE, "00" * 16), (_SHORT, None)],
    ids=["layout3", "layout2", "layout1"],
)
def test_rows_read_in_file_order(data: bytes, unknown: str | None) -> None:
    records = parse_autoquest_records(data)
    assert [(record["quest_chain_id"], record["quest_id"], record["type"]) for record in records] == list(_QUESTS)
    assert {record["unknown_05"] for record in records} == {unknown}


def test_the_page_shows_every_quest() -> None:
    html = file_html(FILE_NAME, file_records(FILE_NAME, _NEWEST))
    assert all(str(quest_chain_id) in html for quest_chain_id, _, _ in _QUESTS)


@pytest.mark.parametrize("data", [_NEWEST[:-1], _BARE[:-1], _SHORT[:-1], _NEWEST + b"\x00", b"\x01"])
def test_a_file_of_another_length_gives_the_error_record(data: bytes) -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_autoquest_records(data)
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]
