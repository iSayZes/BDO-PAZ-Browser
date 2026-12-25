"""`journalinfostaticstatusv2.bss`: the journals of the adventure journal and their books (client 3537 on).

    PABR | u32 journal_count | journal_count x Journal
         | string table | u32 table_start | u32 0
    Journal: u32 journal_key | u32 category | u32 book_count, x Book | 18 string refs

Full layout in docs/file-formats/bss/journalinfostaticstatusv2_bss.md.
"""

from __future__ import annotations

import struct

from _common.pabr_strings import checked_string_table_start, read_string_table
from _common.record_reader import RecordReader


FILE_NAME = "journalinfostaticstatusv2.bss"
_FIRST_FIELD = 0x04

_U8 = struct.Struct("<B")
_U16 = struct.Struct("<H")
_U32 = struct.Struct("<I")
_U16_PAIR = struct.Struct("<HH")
_U32_PAIR = struct.Struct("<II")
_PAGE = struct.Struct("<IHH")

# The string refs after a journal's books, by the Lua getter that returns them.
_JOURNAL_STRINGS = (
    "title_kr",
    "page_base_texture", "page_btn_base_texture", "page_btn_on_texture", "page_btn_click_texture",
    "book_base_texture",
    "book_btn_l_base_texture", "book_btn_l_on_texture", "book_btn_l_click_texture",
    "book_btn_r_base_texture", "book_btn_r_on_texture", "book_btn_r_click_texture",
    "book_hidden_base_texture", "book_left_page_effect", "book_right_page_effect",
    "main_story_select_base_texture", "main_story_select_on_texture", "main_story_select_click_texture",
)
_COVER_STRINGS = ("condition", "texture_normal", "texture_over")


class _JournalReader(RecordReader):
    """Walks the body of the file; `string()` resolves a string table index."""

    def __init__(self, data: bytes) -> None:
        super().__init__(data, _FIRST_FIELD, checked_string_table_start(data, FILE_NAME), FILE_NAME)
        self._strings = read_string_table(data)

    def value(self, fmt: struct.Struct) -> int:
        return self.unpack(fmt)[0]

    def string(self) -> str:
        index = self.value(_U32)
        if index >= len(self._strings):
            raise ValueError(f"string {index:,} at 0x{self.pos - _U32.size:X}, the table has {len(self._strings):,}")
        return self._strings[index]

    def named_strings(self, names: tuple[str, ...]) -> dict[str, str]:
        return {name: self.string() for name in names}


def _page_set(reader: _JournalReader) -> dict:
    condition = reader.string()
    pages = [reader.unpack(_PAGE) for _ in range(reader.value(_U32))]
    return {
        "condition": condition,
        "pages": [
            {"unknown_00": unknown_00, "quest_chain_id": quest_chain_id, "quest_id": quest_id}
            for unknown_00, quest_chain_id, quest_id in pages
        ],
    }


def _book(reader: _JournalReader) -> dict:
    book_key, total_quest_count = reader.unpack(_U16_PAIR)
    quests = [reader.unpack(_U16_PAIR) for _ in range(reader.value(_U32))]
    return {
        "book_key": book_key,
        "total_quest_count": total_quest_count,
        "quests": [{"quest_chain_id": quest_chain_id, "quest_id": quest_id} for quest_chain_id, quest_id in quests],
        "book_type": reader.value(_U8),
        "book_title_kr": reader.string(),
        "scenario_desc_kr": reader.string(),
        "unknown_string": reader.string(),
        "detail_btn_textures": [reader.string() for _ in range(3)],
        "unknown_quests_19": reader.value(_U16),
        "texture_normal": reader.string(),
        "texture_over": reader.string(),
        "unknown_condition": reader.string(),
        "covers": [reader.named_strings(_COVER_STRINGS) for _ in range(reader.value(_U32))],
        "page_sets": [_page_set(reader) for _ in range(reader.value(_U32))],
    }


def _journal(reader: _JournalReader) -> dict:
    journal_key, category = reader.unpack(_U32_PAIR)
    books = [_book(reader) for _ in range(reader.value(_U32))]
    return {"journal_key": journal_key, "category": category, "books": books, **reader.named_strings(_JOURNAL_STRINGS)}


def parse_journalinfostaticstatusv2(data: bytes) -> list[dict]:
    """Every journal in file order, each with its `books`. Raises ValueError unless they fill the file."""
    reader = _JournalReader(data)
    journals = [_journal(reader) for _ in range(reader.value(_U32))]
    if not reader.at_end():
        raise ValueError(f"{reader.remaining():,} bytes left after the last journal at 0x{reader.pos:X}")
    return journals
