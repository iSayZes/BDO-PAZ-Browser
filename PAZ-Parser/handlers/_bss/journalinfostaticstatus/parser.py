"""`journalinfostaticstatus.bss`: the main quest boards of Morning Land and Edania.

    PABR | u32 journal_list_count | journal_list_count x journal list
    | u32 texture_info_count | texture_info_count x u32[21] texture info
    | string table | u32 table_start | u32 0
    journal list: u32 journal_count | journal_count x journal
    journal: u16 chapter_index | u16 ui_type | u16 ui_type_index
             | u16 journal_index | u16 quest_group_no | u16 unknown_0a
             | u32 chapter_string_ref | u32 scenario_desc_ref
             | u32 title_string_ref | u16 unknown_18 | u32 texture_normal_ref
             | u32 texture_over_ref | u32 unknown_22
             | u32[3] detail_btn_texture_id_refs | u32 detail_btn_string_ref
             | u16 unknown_36
             | u32 book_quest_count | book_quest_count x (u32 condition_ref
                   | u16 book_quest_group | u16 book_quest_id | u16 unknown_08)
             | u32 ed_texture_count | ed_texture_count x
                   (u32 texture_normal_ref | u32 texture_over_ref | u16 unknown_08)

The `*_ref` fields and `unknown_22` index the string table; the records
hold their text under the name without `_ref`. Texture info entry `n` is
`ToClient_getJournalTextureInfo(list, n)`. That is Layout 4 (client 3473 on).

Layout 3 (clients 3052 to 3464) has no `unknown_36`. Layout 2 (clients 3002 to
3045) also has only texture info slots 0 to 6, as a list of slots 0 to 2 and one
of slots 3 to 6. Layout 1 (client 2995) has other journals, book quests and ed
textures, with the title key as their only string, and one text per list where
Layout 2 has slots 0 to 2, read here as slot 0. A field or slot its layout does
not have is None. Layouts in docs/file-formats/bss/journalinfostaticstatus_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable, Sequence
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "journalinfostaticstatus.bss"
# ToClient_getJournalTextureInfo(list, 0) to (list, 20).
TEXTURE_INFO_SLOTS = 21

_LIST_COUNT_AT = 4
_U32 = struct.Struct("<I")
_HEAD = struct.Struct("<6H3IH")
_TEXTURES = struct.Struct("<7I")
_U16 = struct.Struct("<H")
_BOOK_QUEST = struct.Struct("<IHHH")
_ED_TEXTURE = struct.Struct("<IIH")
# Layout 1: the head up to unknown_14, its book quest and its ed texture.
_OLD_HEAD = struct.Struct("<6HIHH2I")
_OLD_BOOK_QUEST = struct.Struct("<28s6H")
_OLD_ED_TEXTURE = struct.Struct("<HHII")


def _read_list(reader: RecordReader, item: struct.Struct, what: str) -> list[tuple]:
    (count,) = reader.unpack(_U32)
    if count * item.size > reader.remaining():
        raise ValueError(f"{FILE_NAME} {what} count {count:,} at 0x{reader.pos - 4:X} runs past the rows")
    return [reader.unpack(item) for _ in range(count)]


def _read_book_quests(reader: RecordReader, strings: list[str]) -> list[dict]:
    return [
        {
            "condition": string_at(strings, condition),
            "book_quest_group": group,
            "book_quest_id": quest,
            "unknown_08": unknown_08,
            "unknown_00": None,
            "unknown_1e": None,
            "unknown_24": None,
            "unknown_26": None,
        }
        for condition, group, quest, unknown_08 in _read_list(reader, _BOOK_QUEST, "book quest")
    ]


def _read_ed_textures(reader: RecordReader, strings: list[str]) -> list[dict]:
    return [
        {
            "texture_normal": string_at(strings, normal),
            "texture_over": string_at(strings, over),
            "unknown_08": unknown_08,
            "unknown_02": None,
            "unknown_04": None,
        }
        for normal, over, unknown_08 in _read_list(reader, _ED_TEXTURE, "ed texture")
    ]


def _read_journal(reader: RecordReader, strings: list[str], has_unknown_36: bool) -> dict:
    """A journal of Layouts 4, 3 and 2."""
    (
        chapter_index, ui_type, ui_type_index, journal_index, quest_group_no, unknown_0a,
        chapter_string, scenario_desc, title_string, unknown_18,
    ) = reader.unpack(_HEAD)
    texture_normal, texture_over, unknown_22, btn_0, btn_1, btn_2, detail_btn_string = reader.unpack(_TEXTURES)
    unknown_36 = reader.unpack(_U16)[0] if has_unknown_36 else None
    return {
        "chapter_index": chapter_index,
        "ui_type": ui_type,
        "ui_type_index": ui_type_index,
        "journal_index": journal_index,
        "quest_group_no": quest_group_no,
        "unknown_0a": unknown_0a,
        "chapter_string": string_at(strings, chapter_string),
        "scenario_desc": string_at(strings, scenario_desc),
        "title_string": string_at(strings, title_string),
        "unknown_18": unknown_18,
        "texture_normal": string_at(strings, texture_normal),
        "texture_over": string_at(strings, texture_over),
        "unknown_22": string_at(strings, unknown_22),
        "detail_btn_texture_ids": [string_at(strings, index) for index in (btn_0, btn_1, btn_2)],
        "detail_btn_string": string_at(strings, detail_btn_string),
        "unknown_36": unknown_36,
        "unknown_12": None,
        "unknown_14": None,
        "book_quests": _read_book_quests(reader, strings),
        "ed_textures": _read_ed_textures(reader, strings),
    }


def _read_old_book_quests(reader: RecordReader) -> list[dict]:
    return [
        {
            "condition": None,
            "book_quest_group": group,
            "book_quest_id": quest,
            "unknown_08": unknown_08,
            "unknown_00": unknown_00.hex(),
            "unknown_1e": unknown_1e,
            "unknown_24": unknown_24,
            "unknown_26": unknown_26,
        }
        for unknown_00, unknown_08, unknown_1e, group, quest, unknown_24, unknown_26 in _read_list(
            reader, _OLD_BOOK_QUEST, "book quest"
        )
    ]


def _read_old_ed_textures(reader: RecordReader) -> list[dict]:
    return [
        {
            "texture_normal": None,
            "texture_over": None,
            "unknown_08": unknown_08,
            "unknown_02": unknown_02,
            "unknown_04": unknown_04,
        }
        for unknown_08, unknown_02, *unknown_04 in _read_list(reader, _OLD_ED_TEXTURE, "ed texture")
    ]


def _read_old_journal(reader: RecordReader, strings: list[str]) -> dict:
    """A journal of Layout 1."""
    (
        chapter_index, ui_type, ui_type_index, journal_index, quest_group_no, unknown_0a,
        title_string, unknown_18, unknown_12, *unknown_14,
    ) = reader.unpack(_OLD_HEAD)
    return {
        "chapter_index": chapter_index,
        "ui_type": ui_type,
        "ui_type_index": ui_type_index,
        "journal_index": journal_index,
        "quest_group_no": quest_group_no,
        "unknown_0a": unknown_0a,
        "chapter_string": None,
        "scenario_desc": None,
        "title_string": string_at(strings, title_string),
        "unknown_18": unknown_18,
        "texture_normal": None,
        "texture_over": None,
        "unknown_22": None,
        "detail_btn_texture_ids": None,
        "detail_btn_string": None,
        "unknown_36": None,
        "unknown_12": unknown_12,
        "unknown_14": unknown_14,
        "book_quests": _read_old_book_quests(reader),
        "ed_textures": _read_old_ed_textures(reader),
    }


@dataclass(frozen=True)
class JournalLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    read_journal: Callable[[RecordReader, list[str]], dict]
    # The lists after the journals, one entry per journal list: how many texture info slots each entry fills.
    texture_slots: tuple[int, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


def _read_long_journal(reader: RecordReader, strings: list[str]) -> dict:
    return _read_journal(reader, strings, has_unknown_36=True)


def _read_short_journal(reader: RecordReader, strings: list[str]) -> dict:
    return _read_journal(reader, strings, has_unknown_36=False)


# Newest first.
LAYOUTS = (
    JournalLayout(4, _read_long_journal, (TEXTURE_INFO_SLOTS,), (ClientRange(3473),)),
    JournalLayout(3, _read_short_journal, (TEXTURE_INFO_SLOTS,), (ClientRange(3052, 3464),)),
    JournalLayout(2, _read_short_journal, (3, 4), (ClientRange(3002, 3045),)),
    JournalLayout(1, _read_old_journal, (1,), (ClientRange(2995, 2995),)),
)


def _read_texture_infos(reader: RecordReader, strings: list[str], slots: Sequence[int]) -> list[list[str | None]]:
    """The 21 slots of each journal list, None for a slot the file does not have."""
    lists = [_read_list(reader, struct.Struct(f"<{count}I"), "texture info") for count in slots]
    missing: list[str | None] = [None] * (TEXTURE_INFO_SLOTS - sum(slots))
    return [
        [*(string_at(strings, index) for entry in entries for index in entry), *missing]
        for entries in zip(*lists, strict=True)
    ]


def _parse(
    data: bytes, rows_end: int, strings: list[str], layout: JournalLayout
) -> tuple[list[dict], list[list[str | None]]]:
    reader = RecordReader(data, HEADER_SIZE, rows_end, FILE_NAME)
    journals: list[dict] = []
    for list_index in range(u32(data, _LIST_COUNT_AT)):
        (journal_count,) = reader.unpack(_U32)
        journals.extend(
            {"journal_list_index": list_index, **layout.read_journal(reader, strings)} for _ in range(journal_count)
        )
    texture_infos = _read_texture_infos(reader, strings, layout.texture_slots)
    check_rows_end(data, reader.pos, f"{FILE_NAME} lists")
    return journals, texture_infos


def parse_journalinfostaticstatus(data: bytes) -> tuple[list[dict], list[list[str | None]]]:
    """Every journal in file order, and each journal list's 21 texture info strings,
    read with the first layout, in client order, that fits.

    Raises ValueError on a bad magic, or when under every layout a list runs
    past or ends before the string table.
    """
    rows_end = checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse(data, rows_end, strings, layout))
