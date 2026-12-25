"""journalinfostaticstatusv2.bss preview handler: every book of the adventure journal."""
from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

from table_sort import TableSort

from _common.html import Column, e
from _common.lang import load_handler_strings
from _common.loc import loc_lookup
from _common.pa_text import pa_cell, pa_fields
from _common.quest.quest import quest_title
from _common.row_table import RowTableHandler
from .parser import FILE_NAME, parse_journalinfostaticstatusv2


_LANG_DIR = Path(__file__).parent / "lang"
_EMPTY = "-"
_STORY_PREVIEW_CHARS = 120

# LOC type 138: `str_id1` is the journal key, `str_id2` the book key (0 for the journal
# itself), `str_id3` is 12 on every text and `str_id4` picks the text.
_LOC_JOURNAL = 138
_LOC_GROUP = 12
_JOURNAL_TITLE, _BOOK_TITLE, _BOOK_SCENARIO = 0, 2, 3


def _loc_text(journal_key: int, book_key: int, text: int) -> str:
    return loc_lookup(_LOC_JOURNAL, journal_key, book_key, _LOC_GROUP, text)


def _book_record(journal: dict, book: dict) -> dict:
    journal_key, book_key = journal["journal_key"], book["book_key"]
    first = book["quests"][0] if book["quests"] else None
    return {
        **{key: value for key, value in journal.items() if key != "books"},
        **book,
        "title": _loc_text(journal_key, 0, _JOURNAL_TITLE) or journal["title_kr"],
        **pa_fields("book_title", _loc_text(journal_key, book_key, _BOOK_TITLE) or book["book_title_kr"]),
        **pa_fields("scenario_desc", _loc_text(journal_key, book_key, _BOOK_SCENARIO) or book["scenario_desc_kr"]),
        "first_quest_chain_id": first["quest_chain_id"] if first else None,
        "first_quest_id": first["quest_id"] if first else None,
        "first_quest_title": quest_title(first["quest_chain_id"], first["quest_id"]) if first else "",
    }


class JournalInfoV2Handler(RowTableHandler):
    file_name = FILE_NAME
    lang_dir = _LANG_DIR

    def columns(self, labels: Mapping[str, str]) -> list[Column]:
        return [
            Column(labels["journalId"], "num", sort_key="journal_key"),
            Column(labels["category"], sort_key="category"),
            Column(labels["journal"], sort_key="title"),
            Column(labels["bookId"], "num", sort_key="book_key"),
            Column(labels["bookType"], sort_key="book_type"),
            Column(labels["book"], sort_key="book_title"),
            Column(labels["story"], sort_key="scenario_desc"),
            Column(labels["questCount"], "num", sort_key="total_quest_count"),
            Column(labels["mainId"], "num", sort_key="first_quest_chain_id"),
            Column(labels["subId"], "num", sort_key="first_quest_id"),
            Column(labels["firstQuest"], sort_key="first_quest_title"),
        ]

    def default_sort(self) -> TableSort | None:
        # File order: the client lists the journals in it, and a journal's books follow each other.
        return None

    def read_records(self, data: bytes, companions: dict[str, bytes]) -> list[dict]:
        return [_book_record(journal, book) for journal in parse_journalinfostaticstatusv2(data) for book in journal["books"]]

    def _value_name(self, block: str, value: int) -> str:
        """The name of an enum value from the lang file, else the number."""
        return load_handler_strings(self.lang, _LANG_DIR)[block].get(str(value), str(value))

    def cells(self, record: dict) -> list[str]:
        return [
            e(record["journal_key"]),
            e(self._value_name("categories", record["category"])),
            e(record["title"]) or _EMPTY,
            e(record["book_key"]),
            e(self._value_name("bookTypes", record["book_type"])),
            pa_cell(record, "book_title") or _EMPTY,
            pa_cell(record, "scenario_desc", _STORY_PREVIEW_CHARS) or _EMPTY,
            e(record["total_quest_count"]),
            e(_EMPTY if record["first_quest_chain_id"] is None else record["first_quest_chain_id"]),
            e(_EMPTY if record["first_quest_id"] is None else record["first_quest_id"]),
            e(record["first_quest_title"]) or _EMPTY,
        ]
