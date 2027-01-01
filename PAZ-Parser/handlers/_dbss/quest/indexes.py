"""The quests that give knowledge cards, for the `KNOWLEDGE_QUEST*` lookup indexes.

A quest gives a card with a reward entry of type 5. Its chain is found through
`condition_script`: each `clearquest(<chain>,<quest>)` and `progressquest(...)`
names a quest to do first.
"""

from __future__ import annotations

import re
from collections.abc import Mapping

from _common.quest.quest import pack_quest_id, split_packed_quest_id
from _common.quest.reward_entry import REWARD_KNOWLEDGE
from _common.shared_parse import shared_parse

from .parser import build_quest_index, read_quest_fields

_REWARD_LISTS = ("base_rewards", "select_rewards", "season_rewards")
_REWARD_FIELDS = frozenset(("packed_quest_id", "complete_dialog_key", *_REWARD_LISTS))
_REQUIREMENT_FIELDS = frozenset(("packed_quest_id", "condition_script"))
# Not the negated ones, which ask that a quest is not done or not active.
_REQUIRED_QUEST = re.compile(r"(?<![!\w])(?:clearquest|progressquest)\s*\(\s*(\d+)\s*,\s*(\d+)\s*\)", re.IGNORECASE)

_ALTERNATIVE = re.compile(r"<or>", re.IGNORECASE)
_MIN_LEVEL = re.compile(r"getlevel\(\)\s*>\s*(\d+)", re.IGNORECASE)
# `getLevel()>99;` closes a quest: no character gets there.
_LOCKED_LEVEL = 99

# Packed quest ID -> the packed IDs of the quests its condition names.
Requirements = Mapping[int, tuple[int, ...]]


@shared_parse
def _knowledge_quests(data: bytes) -> list[tuple[int, int, tuple[int, ...]]]:
    """(packed quest ID, dialog key of the NPC that takes it, its cards) of every quest that gives one."""
    quests: list[tuple[int, int, tuple[int, ...]]] = []
    for fields in read_quest_fields(data, build_quest_index(data), _REWARD_FIELDS):
        rewards = (reward for name in _REWARD_LISTS for reward in fields.get(name) or ())
        cards = dict.fromkeys(reward["mental_card_key"] for reward in rewards if reward["reward_type"] == REWARD_KNOWLEDGE)
        if cards:
            quests.append((fields["packed_quest_id"], fields["complete_dialog_key"], tuple(cards)))
    return quests


def hand_in_dialog_keys(data: bytes) -> frozenset[int]:
    """The dialog keys of the NPCs that take a quest which gives a card."""
    return frozenset(key for _quest, key, _cards in _knowledge_quests(data) if key)


def build_knowledge_quest_index(data: bytes) -> dict[int, tuple[int, ...]]:
    """Card -> the packed IDs of the quests that give it, in ascending chain and quest order."""
    quests: dict[int, set[int]] = {}
    for packed_quest_id, _key, cards in _knowledge_quests(data):
        for card_id in cards:
            quests.setdefault(card_id, set()).add(packed_quest_id)
    return {card_id: tuple(sorted(ids, key=split_packed_quest_id)) for card_id, ids in quests.items()}


def build_knowledge_quest_info_index(data: bytes) -> dict[int, tuple[int, ...]]:
    """Packed ID of a quest that gives a card -> (hand-in dialog key, packed ID of its chain's first quest).

    Either is 0 for none: a quest handed in to the Black Spirit has no dialog.
    """
    requirements = _requirements(data)
    return {
        packed_quest_id: (key, chain_start(packed_quest_id, requirements) or 0)
        for packed_quest_id, key, _cards in _knowledge_quests(data)
    }


def _requirements(data: bytes) -> dict[int, tuple[int, ...]]:
    """The requirements of every quest a player can take."""
    return {
        fields["packed_quest_id"]: tuple(
            pack_quest_id(int(chain_id), int(quest_id))
            for chain_id, quest_id in _REQUIRED_QUEST.findall(fields["condition_script"])
        )
        for fields in read_quest_fields(data, build_quest_index(data), _REQUIREMENT_FIELDS)
        if not is_locked(fields["condition_script"])
    }


def is_locked(condition: str) -> bool:
    """Whether every alternative of a quest's condition asks a level no character has."""
    return all(
        any(int(level) >= _LOCKED_LEVEL for level in _MIN_LEVEL.findall(alternative))
        for alternative in _ALTERNATIVE.split(condition)
    )


def chain_start(packed_quest_id: int, requirements: Requirements) -> int | None:
    """The first quest of the group on the way back from a quest, or None when it has none before it.

    A chain can pass through another group and come back, so the walk crosses
    groups but only stops at quests of the quest's own group. Of several first
    quests, such as one per class, the lowest number is taken.
    """
    seen = {packed_quest_id}
    todo = [packed_quest_id]
    starts: set[int] = set()
    while todo:
        quest = todo.pop()
        before = _nearest_in_group(quest, requirements)
        if not before:
            starts.add(quest)
        todo.extend(before - seen)
        seen |= before
    # Quests that only require each other have no first one.
    first = min(starts or seen, key=split_packed_quest_id)
    return None if first == packed_quest_id else first


def _nearest_in_group(packed_quest_id: int, requirements: Requirements) -> set[int]:
    """The closest quests of the same group a quest requires, directly or through other groups."""
    chain_id, _quest_id = split_packed_quest_id(packed_quest_id)
    found: set[int] = set()
    seen = {packed_quest_id}
    todo = [packed_quest_id]
    while todo:
        for required in requirements.get(todo.pop(), ()):
            # A condition can name a quest that is locked or no longer in this client.
            if required in seen or required not in requirements:
                continue
            seen.add(required)
            if split_packed_quest_id(required)[0] == chain_id:
                found.add(required)
            else:
                todo.append(required)
    return found
