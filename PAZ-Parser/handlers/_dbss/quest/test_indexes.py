"""The knowledge quest indexes: rewards, hand-in NPCs, their spawns and the first quest of a chain."""
from __future__ import annotations

import pytest

from _common.quest.quest import pack_quest_id
from _common.region_spawns import build_knowledge_quest_spawn_index
from _dbss.quest.indexes import (
    build_knowledge_quest_index,
    build_knowledge_quest_info_index,
    chain_start,
    is_locked,
)
from tests.fixtures import load_binary_fixture

_ALTAR_OF_THE_CONDEMNED = 3500
_CONDEMNERS_JUDGMENT = pack_quest_id(8000, 73)
_CONDEMNER = 1 << 16 | 47073


def _start(quest: tuple[int, int], requirements: dict[tuple[int, int], tuple[tuple[int, int], ...]]) -> int | None:
    packed = {pack_quest_id(*key): tuple(pack_quest_id(*one) for one in value) for key, value in requirements.items()}
    return chain_start(pack_quest_id(*quest), packed)


@pytest.mark.parametrize(
    ("requirements", "expected"),
    [
        ({(7, 3): ((7, 2),), (7, 2): ((7, 1),), (7, 1): ()}, (7, 1)),
        ({(7, 3): ((7, 5),), (7, 5): (), (7, 1): ((7, 3),)}, (7, 5)),
        ({(7, 3): ((8, 1),), (8, 1): ((7, 2),), (7, 2): ((9, 1),), (9, 1): ()}, (7, 2)),
        ({(7, 3): ((7, 2), (7, 1)), (7, 2): (), (7, 1): ()}, (7, 1)),
        ({(7, 3): ((8, 1),), (8, 1): (), (7, 1): ()}, None),
        ({(7, 3): ((7, 2),), (7, 1): ()}, None),
        ({(7, 3): ((7, 2),), (7, 2): ((7, 3),)}, (7, 2)),
    ],
    ids=["in-order", "starts-at-a-later-number", "through-another-group", "two-starts", "other-group-only", "missing-quest", "loop"],
)
def test_a_chain_starts_at_the_first_quest_of_the_group(
    requirements: dict[tuple[int, int], tuple[tuple[int, int], ...]], expected: tuple[int, int] | None
) -> None:
    assert _start((7, 3), requirements) == (pack_quest_id(*expected) if expected else None)


@pytest.mark.parametrize(
    ("condition", "locked"),
    [("getLevel()>99;", True), ("getLevel()>99;<or>clearquest(7,1);", False), ("getLevel()>55;", False), ("", False)],
)
def test_a_quest_is_locked_when_every_alternative_asks_level_100(condition: str, locked: bool) -> None:
    assert is_locked(condition) is locked


def test_condemners_judgment_gives_the_altar_card_at_the_condemner() -> None:
    data = load_binary_fixture("quest.dbss")

    quests = build_knowledge_quest_index(data)
    info = build_knowledge_quest_info_index(data)

    assert _CONDEMNERS_JUDGMENT in quests[_ALTAR_OF_THE_CONDEMNED]
    assert info[_CONDEMNERS_JUDGMENT] == (_CONDEMNER, pack_quest_id(8000, 1))
    assert {quest for ids in quests.values() for quest in ids} == info.keys()


def test_spawns_are_kept_for_npcs_that_take_a_knowledge_quest() -> None:
    spawn = '<SpawnInfo key="{}" dialogIndex="{}" position="{{1,2,3}}"/>'
    xml = (spawn.format(47073, 1) + spawn.format(47073, 65_000)).encode()

    assert build_knowledge_quest_spawn_index(xml, load_binary_fixture("quest.dbss")) == {_CONDEMNER: (1, 3)}
