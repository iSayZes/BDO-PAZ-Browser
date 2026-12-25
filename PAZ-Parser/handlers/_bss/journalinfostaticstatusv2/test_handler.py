"""The adventure journal books, on the live file and on a small built one."""

from __future__ import annotations

import struct

import pytest

from _common.row_table import ERROR_FIELD
from tests.framework import HandlerCase, run_case
from tests.table_builders import counted_file, file_html, file_records, pabr_file
from .parser import FILE_NAME, parse_journalinfostaticstatusv2


_STRINGS = ["", "Balenos", "Chamber", "A story", "clearquest(21125,38);"]
_EMPTY, _JOURNAL, _BOOK, _STORY, _CONDITION = range(len(_STRINGS))
_JOURNAL_REFS = struct.pack("<18I", _JOURNAL, *(_EMPTY,) * 17)


def _built_book(book_key: int, book_type: int) -> bytes:
    """A book of two quests with one cover and one page set of one page."""
    quests = counted_file([struct.pack("<HH", 21124, 1), struct.pack("<HH", 21125, 1)])
    texts = struct.pack("<B6IH3I", book_type, _BOOK, _STORY, *(_EMPTY,) * 4, 0, *(_EMPTY,) * 3)
    covers = counted_file([struct.pack("<3I", _EMPTY, _EMPTY, _EMPTY)])
    page_sets = counted_file([struct.pack("<I", _CONDITION) + counted_file([struct.pack("<IHH", 1, 2401, 1)])])
    return struct.pack("<HH", book_key, 2) + quests + texts + covers + page_sets


_BODY = counted_file([struct.pack("<II", 1, 0) + counted_file([_built_book(1, 0), _built_book(2, 1)]) + _JOURNAL_REFS])
_BUILT = pabr_file(_BODY, _STRINGS)
CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["title", "book_title", "scenario_desc", "first_quest_title"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[],
)


@pytest.fixture(scope="module")
def records() -> list[dict]:
    return run_case(CASE).records


def test_every_book_has_its_texts_and_quests(records: list[dict]) -> None:
    assert records
    for record in records:
        assert record["title"] and record["book_title"] and record["scenario_desc"]
        assert record["first_quest_title"]
        assert 0 < record["total_quest_count"] <= len(record["quests"])


def test_a_book_key_is_used_once_per_journal(records: list[dict]) -> None:
    keys = {(record["journal_key"], record["book_key"]) for record in records}
    assert len(keys) == len(records)


def test_a_built_journal_gives_one_record_per_book() -> None:
    first, second = file_records(FILE_NAME, _BUILT)
    assert (first["book_key"], first["book_type"], second["book_key"], second["book_type"]) == (1, 0, 2, 1)
    assert (first["title_kr"], first["book_title_kr"], first["scenario_desc_kr"]) == ("Balenos", "Chamber", "A story")
    assert (first["first_quest_chain_id"], first["first_quest_id"]) == (21124, 1)
    assert first["page_sets"][0]["condition"] == "clearquest(21125,38);"
    html = file_html(FILE_NAME, [first, second])
    assert "Main" in html and "Story" in html and "Reward" in html


def test_a_file_with_bytes_after_the_journals_raises() -> None:
    data = pabr_file(_BODY + b"\x00", _STRINGS)
    with pytest.raises(ValueError, match="1 bytes left after the last journal"):
        parse_journalinfostaticstatusv2(data)
    (record,) = file_records(FILE_NAME, data)
    assert f"{FILE_NAME} could not be parsed" in record[ERROR_FIELD]
