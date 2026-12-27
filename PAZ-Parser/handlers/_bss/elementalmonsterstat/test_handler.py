from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.framework import (
    DeclaredCountTest,
    HandlerCase,
    HandlerResult,
    RangeTest,
    SchemaTest,
    TargetTest,
    UserLanguageTest,
    case_id,
    header_count,
    run_case,
)
from tests.table_builders import binary_entry

from _common.character_link import CHARACTERSTATIC_OFFSET_FILE
from .handler import ElementalMonsterStatBssHandler
from .parser import FILE_NAME, parse_elementalmonsterstat_records
from .text import PART_PARTY, PART_SOLO

# Calamity 1 Golden Pig King, the first Donghae (Solo) group (client 2519 onward).
_GOLDEN_PIG_KING = 23608
# Normal Jigwi, the first Hwanghae (Party) group (client 3002 onward).
_JIGWI = 24562
_TOP_SOLO_LEVEL = 9
_ELEMENT_TYPES = (0, 2)

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={CHARACTERSTATIC_OFFSET_FILE: CHARACTERSTATIC_OFFSET_FILE},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name", "weak_aura", "part", "difficulty"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=[
            "character_key", "character_key_dup", "unlock_character_key",
            "unlock_mental_card_key", "offence_stat", "defence_stat", "element_type",
            "level", "group", "is_boss", "monster_part", "show_reward_count",
            "show_rewards", "position_x", "position_y", "position_z", "min_ap",
            "name", "has_character_row", "unlock_character_name",
            "unlock_mental_card_name", "weak_aura", "part", "difficulty",
            "show_rewards_text",
        ]),
        DeclaredCountTest(declared=header_count(offset=0)),
        RangeTest(col="element_type", min_val=_ELEMENT_TYPES[0], max_val=_ELEMENT_TYPES[1]),
        RangeTest(col="level", min_val=0, max_val=_TOP_SOLO_LEVEL),
        RangeTest(col="monster_part", min_val=PART_SOLO, max_val=PART_PARTY),
        UserLanguageTest(fields=["name", "weak_aura", "part", "difficulty"]),
        TargetTest(col="character_key", value=_GOLDEN_PIG_KING, expected={
            "group": 0,
            "level": 0,
            "element_type": 0,
            "is_boss": True,
            "monster_part": PART_SOLO,
            "name": "Golden Pig King",
            "part": "Donghae (Solo)",
            "difficulty": "Calamity 1",
            "weak_aura": "Sun Aura",
            "has_character_row": True,
        }),
        TargetTest(col="character_key", value=_JIGWI, expected={
            "level": 0,
            "is_boss": True,
            "monster_part": PART_PARTY,
            "name": "Jigwi",
            "part": "Hwanghae (Party)",
            "difficulty": "Normal",
        }),
    ],
)


@pytest.fixture(scope="module")
def stat_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_elementalmonsterstat_bss(spec: Any, stat_result: HandlerResult) -> None:
    stat_result.check(spec)


def test_keys_are_unique_and_repeated(stat_result: HandlerResult) -> None:
    keys = [r["character_key"] for r in stat_result.records]
    assert len(keys) == len(set(keys))
    assert all(r["character_key_dup"] == r["character_key"] for r in stat_result.records)


def test_each_group_and_level_has_one_boss(stat_result: HandlerResult) -> None:
    bosses = [(r["group"], r["level"]) for r in stat_result.records if r["is_boss"]]
    assert bosses
    assert len(bosses) == len(set(bosses))


def test_unlock_boss_is_the_boss_one_level_lower(stat_result: HandlerResult) -> None:
    boss_at = {(r["group"], r["level"]): r["character_key"] for r in stat_result.records if r["is_boss"]}
    # Client 3482 gates every difficulty by min_ap alone and has no unlock rows.
    unlocked = [r for r in stat_result.records if r["unlock_character_key"]]
    for r in unlocked:
        assert boss_at.get((r["group"], r["level"] - 1)) == r["unlock_character_key"], r["character_key"]


def test_show_rewards_follow_their_count(stat_result: HandlerResult) -> None:
    for r in stat_result.records:
        assert len(r["show_rewards"]) == r["show_reward_count"]
        assert all(item["count"] > 0 for item in r["show_rewards"])


@pytest.mark.parametrize(
    ("key", "added", "expected"), [("I", b"\x01\x00", 1), ("H", b"", None)], ids=["layout 5", "layout 4"]
)
def test_both_key_widths_read_the_same_boss(key: str, added: bytes, expected: int | None) -> None:
    head = struct.pack(f"<3{key}IffBBBBBI", _JIGWI, _JIGWI, 0, 0, 0.0, 0.0, 0, 1, 10, 1, PART_PARTY, 1)
    row = head + struct.pack("<I4xq", 761337, 2) + struct.pack("<4f", 1.0, 2.0, 3.0, 395.0) + added
    records = parse_elementalmonsterstat_records(struct.pack("<I", 2) + row + row)
    assert len(records) == 2
    for record in records:
        assert (record["character_key"], record["character_key_dup"], record["group"]) == (_JIGWI, _JIGWI, 10)
        assert record["show_rewards"] == [{"item_key": 761337, "count": 2}]
        assert (record["position_x"], record["position_z"], record["min_ap"]) == (1.0, 3.0, 395)
        assert record["unknown_layout_5_show_rewards_10"] == expected


@pytest.mark.parametrize(
    ("parts", "tail", "expected"),
    [
        ((PART_SOLO,), (1.0, 2.0, 3.0, 395.0), (PART_SOLO, 395, "Donghae (Solo)")),
        ((PART_SOLO,), (1.0, 2.0, 3.0), (PART_SOLO, None, "Donghae (Solo)")),
        ((), (1.0, 2.0, 3.0), (None, None, None)),
    ],
    ids=["layout 3", "layout 2", "layout 1"],
)
def test_the_older_layouts_store_reward_keys_alone(parts: tuple, tail: tuple, expected: tuple) -> None:
    """Up to client 3464 a reward has no count, and the oldest rows lack `min_ap` and `monster_part`."""
    head = struct.pack("<3HIffBBBB", _GOLDEN_PIG_KING, _GOLDEN_PIG_KING, 0, 11742, 9.0, 4.0, 2, 6, 7, 1) + bytes(parts)
    row = head + struct.pack("<II", 1, 761337) + struct.pack(f"<{len(tail)}f", *tail)
    handler = ElementalMonsterStatBssHandler()
    handler.lang = "en"

    records = handler.get_records(struct.pack("<I", 2) + row * 2, binary_entry(FILE_NAME), {})

    assert len(records) == 2
    for record in records:
        assert (record["monster_part"], record["min_ap"], record["part"]) == expected
        assert (record["level"], record["group"], record["position_z"]) == (6, 7, 3.0)
        assert record["show_rewards"] == [{"item_key": 761337, "count": None}]
        # Before the Hwanghae (Party) bosses every level is a Calamity.
        assert record["difficulty"] == "Calamity 7"
    assert "None" not in handler.render_records_page(records, 0, 2)
