from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.fixtures import load_binary_fixture
from tests.framework import (
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    TargetTest,
    case_id,
    run_case,
)

from _bss.stringtable.text import STRINGTABLE_FILE
from _common.texture_string import TEXTURE_STRING_COMBINE
from .parser import FILE_NAME, TEXTURE_INFO_SLOTS, parse_journalinfostaticstatus


# Morning Land's first card tracks quest chain 8503 (its chapter key
# LUA_MORNINGLAND_QUESTBOARD_TAB1); the same card on clients 3251 and 3482.
_FIRST_MORNING_LAND_CHAIN = 8503
_MORNING_LAND_TAB1 = "LUA_MORNINGLAND_QUESTBOARD_TAB1"


CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={STRINGTABLE_FILE: STRINGTABLE_FILE, TEXTURE_STRING_COMBINE: TEXTURE_STRING_COMBINE},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["chapter_text", "title_text", "scenario_text"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(
            required_keys=[
                "journal_list_index", "chapter_index", "ui_type", "ui_type_index", "journal_index", "quest_group_no",
                "unknown_0a", "chapter_string", "scenario_desc", "title_string", "unknown_18", "texture_normal",
                "texture_over", "unknown_22", "detail_btn_texture_ids", "detail_btn_string", "unknown_36",
                "book_quests", "ed_textures", "chapter_text", "title_text", "scenario_text", "book_quests_text",
            ],
        ),
        RangeTest(col="ui_type", min_val=0, max_val=1),
        TargetTest(
            col="quest_group_no",
            value=_FIRST_MORNING_LAND_CHAIN,
            expected={"journal_list_index": 0, "chapter_string": _MORNING_LAND_TAB1},
        ),
    ],
)


@pytest.fixture(scope="module")
def journal_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_journalinfostaticstatus_bss(spec: Any, journal_result: HandlerResult) -> None:
    journal_result.check(spec)


def test_cards_are_unique_per_board(journal_result: HandlerResult) -> None:
    cards = [
        (r["journal_list_index"], r["chapter_index"], r["ui_type_index"], r["journal_index"])
        for r in journal_result.records
    ]
    assert len(cards) == len(set(cards))


def test_every_board_has_its_texture_info() -> None:
    journals, texture_infos = parse_journalinfostaticstatus(load_binary_fixture(FILE_NAME))
    assert len(texture_infos) == len({journal["journal_list_index"] for journal in journals})
    assert all(len(slots) == TEXTURE_INFO_SLOTS for slots in texture_infos)


def test_every_card_has_a_book_quest_and_an_ed_texture(journal_result: HandlerResult) -> None:
    for record in journal_result.records:
        assert record["book_quests"], record["quest_group_no"]
        assert record["ed_textures"], record["quest_group_no"]


def test_every_game_key_has_english_text(journal_result: HandlerResult) -> None:
    """With English LOC each chapter and title key resolves to text, not the key itself."""
    unresolved = [
        key for r in journal_result.records
        for key, text in ((r["chapter_string"], r["chapter_text"]), (r["title_string"], r["title_text"]))
        if key and text == key
    ]
    assert not unresolved, unresolved


_STRINGS = ("", "TITLE", "Normal", "Over", "clearquest(1,2);", "Slot0", "Slot3")


def _pabr(body: bytes) -> bytes:
    """A one-list PABR file around `body`, with `_STRINGS` as its string table."""
    rows = b"PABR" + struct.pack("<I", 1) + body
    strings = b"".join(struct.pack("<BI", 0, len(text)) + text.encode("ascii") for text in _STRINGS)
    return rows + struct.pack("<I", len(_STRINGS)) + strings + struct.pack("<II", len(rows), 0)


def _journal(unknown_36: bytes) -> bytes:
    """A journal count of 1 and a journal of Layouts 4, 3 and 2 with one book quest and one ed texture."""
    return b"".join((
        struct.pack("<I", 1),
        struct.pack("<6H3IH", 1, 0, 2, 3, 8503, 27, 0, 0, 1, 0),
        struct.pack("<7I", 2, 3, 0, 0, 0, 0, 0),
        unknown_36,
        struct.pack("<IIHHH", 1, 4, 8700, 1, 30),
        struct.pack("<IIIH", 1, 2, 3, 23),
    ))


_SLOTS_21 = struct.pack("<22I", 1, 5, 0, 0, 6, *([0] * 17))
_SLOTS_3_AND_4 = struct.pack("<4I", 1, 5, 0, 0) + struct.pack("<5I", 1, 6, 0, 0, 0)


@pytest.mark.parametrize(
    ("unknown_36", "slots", "slot_count"),
    [(b"\x31\x01", _SLOTS_21, 21), (b"", _SLOTS_21, 21), (b"", _SLOTS_3_AND_4, 7)],
    ids=["layout 4", "layout 3", "layout 2"],
)
def test_a_small_table_reads_back(unknown_36: bytes, slots: bytes, slot_count: int) -> None:
    (journal,), (texture_info,) = parse_journalinfostaticstatus(_pabr(_journal(unknown_36) + slots))

    assert (journal["ui_type_index"], journal["journal_index"], journal["quest_group_no"]) == (2, 3, 8503)
    assert (journal["title_string"], journal["texture_normal"], journal["texture_over"]) == ("TITLE", "Normal", "Over")
    assert journal["unknown_36"] == (305 if unknown_36 else None)
    (book_quest,), (ed_texture,) = journal["book_quests"], journal["ed_textures"]
    assert (book_quest["condition"], book_quest["book_quest_group"], book_quest["book_quest_id"]) == (
        "clearquest(1,2);", 8700, 1,
    )
    assert (ed_texture["texture_normal"], ed_texture["texture_over"], ed_texture["unknown_08"]) == ("Normal", "Over", 23)
    assert (texture_info[0], texture_info[3]) == ("Slot0", "Slot3")
    assert [slot is not None for slot in texture_info] == [n < slot_count for n in range(TEXTURE_INFO_SLOTS)]


def test_layout_1_reads_its_journal_in_the_newer_shape() -> None:
    body = b"".join((
        struct.pack("<I", 1),
        struct.pack("<6HIHH2I", 1, 0, 2, 3, 8503, 30, 1, 0, 0xCCC7, 3610, 3611),
        struct.pack("<I28s6H", 1, bytes(28), 30, 51, 8700, 1, 389, 0),
        struct.pack("<IHHII", 1, 23, 60304, 3612, 3613),
        struct.pack("<II", 1, 5),
    ))
    (journal,), (texture_info,) = parse_journalinfostaticstatus(_pabr(body))

    assert (journal["ui_type_index"], journal["quest_group_no"], journal["title_string"]) == (2, 8503, "TITLE")
    assert (journal["unknown_12"], journal["unknown_14"]) == (0xCCC7, [3610, 3611])
    missing = ("chapter_string", "scenario_desc", "texture_normal", "texture_over", "detail_btn_string", "unknown_36")
    assert [journal[field] for field in missing] == [None] * len(missing)
    assert journal["book_quests"] == [{
        "condition": None, "book_quest_group": 8700, "book_quest_id": 1, "unknown_08": 30,
        "unknown_00": "00" * 28, "unknown_1e": 51, "unknown_24": 389, "unknown_26": 0,
    }]
    assert journal["ed_textures"] == [{
        "texture_normal": None, "texture_over": None, "unknown_08": 23, "unknown_02": 60304, "unknown_04": [3612, 3613],
    }]
    assert texture_info == ["Slot0", *[None] * (TEXTURE_INFO_SLOTS - 1)]
