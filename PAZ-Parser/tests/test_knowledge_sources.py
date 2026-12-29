"""Where a knowledge card can be had: its spots, the NPCs that give it and their conditions."""
from __future__ import annotations

import struct
from collections.abc import Iterator

import pytest

import knowledge_sources
from _common.lookup_index import IndexKind, init_index
from _common.region_spawns import build_dialog_spawn_index
from _dbss.detail_dialog.knowledge import build_knowledge_dialog_condition_index, build_knowledge_dialog_index
from knowledge_sources import (
    Condition,
    card_spots,
    dialog_sources,
    givers_at,
    merged_alternatives,
    parse_condition,
    quest_sources,
    quests_at,
)
from tests.fixtures import load_binary_fixture

# IDs no client has, so LOC never names them, loaded or not.
_CARD = 9_000_001
_OTHER_CARD = 9_000_002
_UNNAMED_NPC = 9_000_003
# A dialog key holds an NPC ID in 16 bits, so these can have a name. Their tests compare IDs only.
_NPC = 65_001
_OTHER_NPC = 65_002
_KINDS = (
    IndexKind.KNOWLEDGE_CARD_POSITION,
    IndexKind.KNOWLEDGE_CHARACTERS,
    IndexKind.KNOWLEDGE_DIALOGS,
    IndexKind.KNOWLEDGE_DIALOG_CONDITIONS,
    IndexKind.DIALOG_SPAWN,
    IndexKind.KNOWLEDGE_QUESTS,
    IndexKind.KNOWLEDGE_QUEST_INFO,
    IndexKind.KNOWLEDGE_QUEST_SPAWN,
)


def _key(npc_id: int, dialog_index: int) -> int:
    return dialog_index << 16 | npc_id


@pytest.fixture(autouse=True)
def indexes() -> Iterator[None]:
    yield
    for kind in _KINDS:
        init_index(kind, None)


def test_a_card_has_its_own_position_and_every_spawn_of_its_npcs() -> None:
    init_index(IndexKind.KNOWLEDGE_CARD_POSITION, {_CARD: (0, 7, 0)})
    init_index(IndexKind.KNOWLEDGE_DIALOGS, {_CARD: (_key(_NPC, 1),)})
    init_index(IndexKind.KNOWLEDGE_CHARACTERS, {_OTHER_CARD: (_OTHER_NPC,)})
    init_index(
        IndexKind.DIALOG_SPAWN,
        {
            # The second is the card's own position, some cm off.
            _key(_NPC, 1): (5000, 6000, 30, -40),
            # The NPC does not give the card in this dialog.
            _key(_NPC, 2): (90_000, 90_000),
            _key(_OTHER_NPC, 1): (5010, 6010),
            _key(_OTHER_NPC, 3): (-7000, 0),
        },
    )

    assert card_spots() == {_CARD: ((0, 0), (5000, 6000)), _OTHER_CARD: ((5000, 6000), (-7000, 0))}


def test_an_npc_is_listed_once_with_the_conditions_of_all_its_options() -> None:
    init_index(IndexKind.KNOWLEDGE_DIALOGS, {_CARD: (_key(_NPC, 1), _key(_NPC, 2), _key(_OTHER_NPC, 1))})
    init_index(IndexKind.KNOWLEDGE_DIALOG_CONDITIONS, {_CARD: f"getLevel()>9;\n!getknowledge({_CARD});\ngetLevel()>9;"})
    init_index(IndexKind.DIALOG_SPAWN, {_key(_NPC, 1): (1, 2), _key(_NPC, 2): (3000, 4000)})

    first, second = dialog_sources(_CARD)

    assert (first.character_id, first.spots) == (_NPC, ((1, 2), (3000, 4000)))
    assert first.alternatives == ((Condition("level", count=9),), ())
    assert (second.character_id, second.spots) == (_OTHER_NPC, ())


def test_givers_at_a_spot_are_the_npcs_that_stand_there() -> None:
    init_index(IndexKind.KNOWLEDGE_DIALOGS, {_CARD: (_key(_NPC, 1),)})
    init_index(IndexKind.KNOWLEDGE_DIALOG_CONDITIONS, {_CARD: ""})
    # Both NPCs give it when talked to, and the first is not listed twice.
    init_index(IndexKind.KNOWLEDGE_CHARACTERS, {_CARD: (_NPC, _OTHER_NPC)})
    init_index(IndexKind.DIALOG_SPAWN, {_key(_NPC, 1): (0, 0), _key(_OTHER_NPC, 5): (10, 10, 9000, 0)})

    assert [giver.character_id for giver in givers_at(_CARD, (0, 0))] == [_NPC, _OTHER_NPC]
    assert [giver.character_id for giver in givers_at(_CARD, (9000, 0))] == [_OTHER_NPC]
    assert givers_at(_CARD, (500_000, 0)) == ()


def test_a_quest_places_its_card_at_the_npc_that_takes_it() -> None:
    first, last, by_spirit = 1 << 16 | 65_001, 9 << 16 | 65_001, 2 << 16 | 65_002
    init_index(IndexKind.KNOWLEDGE_QUESTS, {_CARD: (last, by_spirit), _OTHER_CARD: (by_spirit,)})
    init_index(IndexKind.KNOWLEDGE_QUEST_INFO, {last: (_key(_NPC, 519), first), by_spirit: (0, 0)})
    init_index(IndexKind.KNOWLEDGE_QUEST_SPAWN, {_key(_NPC, 519): (5000, 6000)})

    handed_in, spirit = quest_sources(_CARD)

    assert (handed_in.quest.chain_id, handed_in.quest.quest_id) == (65_001, 9)
    assert handed_in.start is not None and handed_in.start.quest_id == 1
    assert (handed_in.character_id, handed_in.dialog_index, handed_in.spots) == (_NPC, 519, ((5000, 6000),))
    assert (spirit.start, spirit.character_id, spirit.character_name, spirit.spots) == (None, 0, "", ())
    assert card_spots() == {_CARD: ((5000, 6000),)}
    assert quests_at(_CARD, (5000, 6000)) == (handed_in,)
    assert quests_at(_CARD, (90_000, 0)) == ()


@pytest.mark.parametrize(
    ("condition", "expected"),
    [
        (f"!getKnowledge({_CARD});", ((),)),
        ("checkexplore(9000001, -1)", ((Condition("notExplored", "9000001"),),)),
        ("getItemCount(9000001,0) > 1;", ((Condition("items", "9000001", 2),),)),
        (
            f"getintimacy({_UNNAMED_NPC})>100;<or>getknowledge({_OTHER_CARD});",
            ((Condition("amity", str(_UNNAMED_NPC), 100),), (Condition("learned", str(_OTHER_CARD)),)),
        ),
        ("!checkFieldType(hadumField);", ((Condition("script", "!checkFieldType(hadumField)"),),)),
        ("getItemCount(9000001,0)<1;", ((Condition("script", "getItemCount(9000001,0)<1"),),)),
    ],
    ids=["own-card", "explore", "item-count", "or", "name-argument", "unknown-sign"],
)
def test_conditions_become_terms_the_page_can_name(condition: str, expected: tuple[tuple[Condition, ...], ...]) -> None:
    assert parse_condition(condition, _CARD) == expected


def test_a_quest_step_is_the_objective_with_its_number(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(knowledge_sources, "loc_lookup", lambda *key: "Ask Kubo;Ask Maopan;" if key == (18, 7, 1, 0, 3) else "")

    assert parse_condition("!checkQuestCondition(7,1,1);checkquestcondition(7,1,0);", _CARD) == (
        (Condition("objectiveNotDone", "Ask Maopan"), Condition("objectiveDone", "Ask Kubo")),
    )
    # A step past the last objective, or a quest without texts, stays the script.
    assert [term.kind for term in parse_condition("checkquestcondition(7,1,2);checkquestcondition(8,1,0);", _CARD)[0]] == ["script"] * 2


@pytest.mark.parametrize(
    ("condition", "kinds"),
    [
        ("checkclass(900);<or>!checkclass(900);", [()]),
        ("getLevel()>9;checkclass(900);<or>!checkclass(900);getLevel()>9;", [("level",)]),
        ("checkclass(900);clearquest(7,1);<or>!checkclass(900);<or>checkclass(900);!clearquest(7,1);", [()]),
        ("checkclass(900);<or>!checkclass(901);", [("class",), ("notClass",)]),
        ("getLevel()>9;checkclass(900);<or>!checkclass(900);", [("level", "class"), ("notClass",)]),
    ],
    ids=["any-class", "same-other-term", "in-two-steps", "another-class", "other-terms-differ"],
)
def test_opposite_options_are_merged(condition: str, kinds: list[tuple[str, ...]]) -> None:
    merged = merged_alternatives(parse_condition(condition, _CARD))

    assert [tuple(term.kind for term in terms) for terms in merged] == kinds


def test_quests_that_share_a_name_are_not_opposites() -> None:
    done, not_done = Condition("questDone", "Rest", ids=(7, 1)), Condition("questNotDone", "Rest", ids=(7, 2))

    assert merged_alternatives(((done,), (not_done,))) == ((done,), (not_done,))


def test_spawns_are_kept_for_npcs_with_a_dialog() -> None:
    dialogs = b"PABR" + struct.pack("<I", 1) + struct.pack("<HHII", _NPC, 1, 0, 0) + bytes(12)
    spawn = '<SpawnInfo key="{}" dialogIndex="{}" position="{{{}}}" isUseCustomSpawnTimeData="False"/>\r\n'
    xml = "".join(
        spawn.format(*row)
        for row in (
            (_NPC, 1, "-1.12386e+06,12830.7,17.6"),
            (_NPC, 1, "-1.12386e+06,12830.7,17.6"),
            (_NPC, 1, "5,0,6"),
            (_NPC, 2, "1,0,1"),
            (70_000, 1, "1,0,1"),
        )
    ).encode()

    assert build_dialog_spawn_index(xml, dialogs) == {_key(_NPC, 1): (-1_123_860, 18, 5, 6)}


def test_ludwig_gives_the_baeza_island_card_in_two_options() -> None:
    tables = (load_binary_fixture("detail_dialog.dbss"), load_binary_fixture("detail_dialogoffset.dbss"))
    baeza_island, ludwig = 3284, _key(50533, 1)

    dialogs = build_knowledge_dialog_index(*tables)
    conditions = build_knowledge_dialog_condition_index(*tables)

    assert set(dialogs[baeza_island]) == {ludwig}
    assert any("checkexplore" in line for line in conditions[baeza_island].split("\n"))
    assert dialogs.keys() == conditions.keys()
    assert all(len(keys) == len(conditions[card_id].split("\n")) for card_id, keys in dialogs.items())
