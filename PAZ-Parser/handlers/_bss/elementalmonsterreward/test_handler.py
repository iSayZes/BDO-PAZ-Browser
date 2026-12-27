from __future__ import annotations

import struct
from dataclasses import replace
from typing import Any

import pytest

from tests.fixtures import load_binary_fixture
from tests.framework import (
    HandlerCase,
    HandlerResult,
    SchemaTest,
    TargetTest,
    UserLanguageTest,
    case_id,
    run_case,
)

from _bss.elementalmonsterstat.parser import FILE_NAME as STAT_FILE, boss_difficulties
from .parser import FILE_NAME, parse_elementalmonsterreward
from .text import rank_label

# Calamity 1 Golden Pig King, the first Donghae (Solo) group (client 2519 onward).
_GOLDEN_PIG_KING = 23608
_FIRST_RANK = 1

CASE = HandlerCase(
    handler_name=FILE_NAME,
    data_file=FILE_NAME,
    companion_files={STAT_FILE: STAT_FILE},
    loc_file="languagedata_en.loc",
    uses_loc=True,
    loc_fields=["name", "part", "difficulty", "rank_label"],
    internal_path=f"gamecommondata/binary/{FILE_NAME}",
    tests=[
        SchemaTest(required_keys=[
            "character_key", "name", "is_part2", "has_stat_row", "part", "level",
            "difficulty", "rank", "rank_label", "rewards", "rewards_text",
        ]),
        UserLanguageTest(fields=["name", "part", "difficulty", "rank_label"]),
        TargetTest(col="character_key", value=_GOLDEN_PIG_KING, expected={
            "name": "Golden Pig King",
            "is_part2": False,
            "has_stat_row": True,
            "part": "Donghae (Solo)",
            "difficulty": "Calamity 1",
            "rank": _FIRST_RANK,
            "rank_label": "#1",
        }),
    ],
)


@pytest.fixture(scope="module")
def reward_result(request: Any) -> HandlerResult:
    result = getattr(request.module, "_HANDLER_RESULT", None)
    if result is None:
        result = run_case(replace(CASE, tests=[]))
        request.module._HANDLER_RESULT = result
    return result


@pytest.mark.parametrize("spec", CASE.tests, ids=case_id)
def test_elementalmonsterreward_bss(spec: Any, reward_result: HandlerResult) -> None:
    reward_result.check(spec)


def test_first_table_holds_the_declared_bosses() -> None:
    data = load_binary_fixture(FILE_NAME)
    (declared,) = struct.unpack_from("<I", data, 0)
    tables = parse_elementalmonsterreward(data)
    assert len(tables.records) == declared
    assert len({r["character_key"] for r in tables.records}) == declared


def test_every_boss_is_a_boss_of_elementalmonsterstat() -> None:
    tables = parse_elementalmonsterreward(load_binary_fixture(FILE_NAME))
    bosses = boss_difficulties(load_binary_fixture(STAT_FILE))
    keys = {r["character_key"] for r in tables.records + tables.part2_records}
    assert keys <= bosses.keys()


def test_rank_tiers_rise_within_a_boss() -> None:
    tables = parse_elementalmonsterreward(load_binary_fixture(FILE_NAME))
    for record in tables.records + tables.part2_records:
        ranks = [tier["rank"] for tier in record["rank_tiers"]]
        assert ranks == sorted(set(ranks)), record["character_key"]
        assert all(len(tier["rewards"]) == tier["reward_count"] for tier in record["rank_tiers"])


def test_rank_labels_follow_the_window() -> None:
    assert rank_label(1, None, "#{rank}") == "#1"
    assert rank_label(5, 1, "#{rank}") == "#2 ~ #5"
    assert rank_label(50, None, "#{rank}") == "~ #50"


@pytest.mark.parametrize("key", ["I", "H"], ids=["layout 4", "layout 3"])
def test_both_key_widths_read_the_same_rewards(key: str) -> None:
    item = struct.pack("<I4xq", 790001, 1)
    ranked = struct.pack(f"<{key}IIQ", _GOLDEN_PIG_KING, 1, _FIRST_RANK, 1) + item + struct.pack("<Q", 1) + item
    unranked = struct.pack(f"<{key}IQ", 24562, 0, 0)
    tables = parse_elementalmonsterreward(struct.pack("<I", 1) + ranked + struct.pack("<I", 1) + unranked)
    rewards = [{"item_key": 790001, "count": 1}]
    assert [r["character_key"] for r in (*tables.records, *tables.part2_records)] == [_GOLDEN_PIG_KING, 24562]
    assert tables.records[0]["rank_tiers"] == [{"rank": _FIRST_RANK, "reward_count": 1, "rewards": rewards}]
    assert tables.records[0]["base_rewards"] == rewards
    assert tables.part2_records[0]["rank_tiers"] == tables.part2_records[0]["base_rewards"] == []


@pytest.mark.parametrize("has_part2", [True, False], ids=["layout 2", "layout 1"])
def test_the_older_layouts_store_one_item_per_tier(has_part2: bool) -> None:
    """Up to client 3464 a tier and a base row are one item with a u16 count, and item 0 is no reward."""
    ranked = struct.pack("<HIIIHIH", _GOLDEN_PIG_KING, 1, _FIRST_RANK, 790001, 2, 790002, 1)
    party = struct.pack("<HIIIHIH", 24562, 1, 50, 761113, 1, 0, 0)
    data = struct.pack("<I", 1) + ranked + (struct.pack("<I", 1) + party if has_part2 else b"")

    tables = parse_elementalmonsterreward(data)

    (record,) = tables.records
    assert record["rank_tiers"] == [
        {"rank": _FIRST_RANK, "reward_count": 1, "rewards": [{"item_key": 790001, "count": 2}]}
    ]
    assert (record["base_reward_count"], record["base_rewards"]) == (1, [{"item_key": 790002, "count": 1}])
    assert [r["character_key"] for r in tables.part2_records] == ([24562] if has_part2 else [])
    assert all((r["base_reward_count"], r["base_rewards"]) == (0, []) for r in tables.part2_records)
