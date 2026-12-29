"""Where a knowledge card can be had: the NPCs and quests that give it, and every spot on the map.

The spots of a card are its own `mentalcard.dbss` position, each spawn point of
the NPCs whose dialog gives it (`detail_dialog.dbss`), those of the NPCs that
give it when talked to (`KNOWLEDGE_CHARACTERS`), and those of the NPCs that
take a quest which rewards it (`quest.dbss`). The client has no spawn
points of monsters, so a card from a monster has only its own position.
"""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Iterator
from dataclasses import dataclass, field, replace

from _common.loc import loc_lookup, loc_text
from _common.lookup_index import IndexKind, index_entries, lookup
from _common.pa_text import strip_pa_tags

Spot = tuple[int, int]

# LOC types of the names, as the `_common` modules of the same tables, which
# the core may not import (`handler_api.py`).
_LOC_ITEM = 0
_LOC_CHARACTER = 6
_LOC_QUEST = 18
# LOC type 18 sub-field of the objectives, one per `;`.
_LOC_QUEST_OBJECTIVES = 3
_LOC_CLASS = 21
_LOC_NODE = 29
_LOC_CARD = 34

# A dialog key is `dialog_index << 16 | npc_id` (`_common/quest/dialog_key.py`).
_NPC_MASK = 0xFFFF
_DIALOG_INDEX_SHIFT = 16
# A packed quest ID is `quest_id << 16 | chain_id` (`_common/quest/quest.py`).
_QUEST_CHAIN_MASK = 0xFFFF
_QUEST_ID_SHIFT = 16
# Spots this close are one: the spawn file rounds to six digits, so an NPC and
# its card's own position can be some cm apart.
_SAME_SPOT_CM = 100

# Kinds that say the opposite of each other about the same thing.
_OPPOSITES = {
    "class": "notClass",
    "learned": "notLearned",
    "questDone": "questNotDone",
    "questActive": "questNotActive",
    "objectiveDone": "objectiveNotDone",
}
_OPPOSITE_OF = _OPPOSITES | {opposite: kind for kind, opposite in _OPPOSITES.items()}

_ALTERNATIVE = re.compile(r"<or>", re.IGNORECASE)
_TERM = re.compile(r"(!?)(\w+)\(([^()]*)\)\s*(?:([<>])\s*(\d+))?")


@dataclass(frozen=True)
class Condition:
    """One term of a dialog option's condition.

    `kind` picks the page's text (`knowledge.condition.<kind>`), with `name`
    and `count` as its values. The kind `script` is a term without a text;
    its `name` is the term as the client has it.
    """

    kind: str
    name: str = ""
    count: int = 0
    # The term's arguments, as two quests can have one name.
    ids: tuple[int, ...] = field(default=(), compare=False)

    def is_opposite_of(self, other: Condition) -> bool:
        return self.ids == other.ids and _OPPOSITE_OF.get(self.kind) == other.kind

    def to_dict(self) -> dict:
        return {"kind": self.kind, "name": self.name, "count": self.count}


@dataclass(frozen=True)
class DialogSource:
    """An NPC whose dialog gives the card."""

    character_id: int
    name: str
    spots: tuple[Spot, ...]
    # Each one is enough on its own; an empty one asks nothing but not having the card.
    alternatives: tuple[tuple[Condition, ...], ...]

    def to_dict(self) -> dict:
        return {
            "characterId": self.character_id,
            "name": self.name,
            "spots": [list(spot) for spot in self.spots],
            "alternatives": [[condition.to_dict() for condition in terms] for terms in self.alternatives],
        }


@dataclass(frozen=True)
class QuestRef:
    chain_id: int
    quest_id: int
    name: str

    def to_dict(self) -> dict:
        return {"chainId": self.chain_id, "questId": self.quest_id, "name": self.name}


@dataclass(frozen=True)
class QuestSource:
    """A quest that rewards the card."""

    quest: QuestRef
    # The first quest of its chain, None when no quest of its group comes before it.
    start: QuestRef | None
    # The NPC that takes the quest, 0 and '' for none (the Black Spirit).
    character_id: int
    character_name: str
    # Which dialog of the NPC takes it.
    dialog_index: int
    spots: tuple[Spot, ...]

    def to_dict(self) -> dict:
        return {
            **self.quest.to_dict(),
            "start": self.start.to_dict() if self.start else None,
            "characterId": self.character_id,
            "characterName": self.character_name,
            "dialogIndex": self.dialog_index,
            "spots": [list(spot) for spot in self.spots],
        }


class _SpotMerger:
    """Gives spots within `_SAME_SPOT_CM` of an earlier one that one's position."""

    def __init__(self) -> None:
        self._cells: dict[Spot, list[Spot]] = defaultdict(list)

    def merged(self, spot: Spot) -> Spot:
        x, z = spot
        column, row = x // _SAME_SPOT_CM, z // _SAME_SPOT_CM
        for near in ((column + i, row + j) for i in (-1, 0, 1) for j in (-1, 0, 1)):
            for other in self._cells.get(near, ()):
                if (other[0] - x) ** 2 + (other[1] - z) ** 2 <= _SAME_SPOT_CM**2:
                    return other
        self._cells[column, row].append(spot)
        return spot


def card_spots() -> dict[int, tuple[Spot, ...]]:
    """Card -> every spot it can be had at, its own position first; cards without one are left out."""
    merger = _SpotMerger()
    spots: dict[int, dict[Spot, None]] = defaultdict(dict)
    for card_id, position in index_entries(IndexKind.KNOWLEDGE_CARD_POSITION).items():
        if isinstance(position, tuple) and len(position) == 3:
            spots[card_id][merger.merged((position[0], position[2]))] = None

    of_character: dict[int, list[int]] = defaultdict(list)
    for key in index_entries(IndexKind.DIALOG_SPAWN):
        of_character[key & _NPC_MASK].append(key)

    for card_id, keys in index_entries(IndexKind.KNOWLEDGE_DIALOGS).items():
        for key in keys if isinstance(keys, tuple) else ():
            spots[card_id].update(dict.fromkeys(map(merger.merged, _spawns(key))))
    for card_id, characters in index_entries(IndexKind.KNOWLEDGE_CHARACTERS).items():
        for character_id in characters if isinstance(characters, tuple) else ():
            for key in of_character.get(character_id, ()):
                spots[card_id].update(dict.fromkeys(map(merger.merged, _spawns(key))))
    for card_id in index_entries(IndexKind.KNOWLEDGE_QUESTS):
        for _quest, key, _start in _quests_of(card_id):
            spots[card_id].update(dict.fromkeys(map(merger.merged, _hand_in_spawns(key))))
    return {card_id: tuple(found) for card_id, found in spots.items() if found}


def quest_sources(card_id: int) -> tuple[QuestSource, ...]:
    """The quests that reward the card, by chain and quest ID."""
    return tuple(
        QuestSource(
            quest=_quest_ref(quest),
            start=_quest_ref(start) if start else None,
            character_id=(character_id := key & _NPC_MASK),
            character_name=localized_name(_LOC_CHARACTER, character_id, IndexKind.CHARACTER_NAME_KR) if character_id else "",
            dialog_index=key >> _DIALOG_INDEX_SHIFT,
            spots=_hand_in_spawns(key),
        )
        for quest, key, start in _quests_of(card_id)
    )


def quests_at(card_id: int, spot: Spot) -> tuple[QuestSource, ...]:
    """The quests that reward the card and are handed in at the spot."""
    return tuple(source for source in quest_sources(card_id) if _is_at(source.spots, spot))


def _quests_of(card_id: int) -> Iterator[tuple[int, int, int]]:
    """(packed quest ID, hand-in dialog key, packed ID of the chain's first quest) of each quest of the card."""
    quests = lookup(IndexKind.KNOWLEDGE_QUESTS, card_id)
    for quest in quests if isinstance(quests, tuple) else ():
        info = lookup(IndexKind.KNOWLEDGE_QUEST_INFO, quest)
        if isinstance(info, tuple) and len(info) == 2:
            yield quest, *info


def _quest_ref(packed_quest_id: int) -> QuestRef:
    chain_id, quest_id = packed_quest_id & _QUEST_CHAIN_MASK, packed_quest_id >> _QUEST_ID_SHIFT
    return QuestRef(chain_id, quest_id, _quest_name(chain_id, quest_id))


def dialog_sources(card_id: int) -> tuple[DialogSource, ...]:
    """The NPCs whose dialog gives the card, one entry per NPC, by character ID."""
    keys = lookup(IndexKind.KNOWLEDGE_DIALOGS, card_id)
    conditions = lookup(IndexKind.KNOWLEDGE_DIALOG_CONDITIONS, card_id)
    if not isinstance(keys, tuple) or not isinstance(conditions, str):
        return ()
    spots: dict[int, dict[Spot, None]] = defaultdict(dict)
    alternatives: dict[int, dict[tuple[Condition, ...], None]] = defaultdict(dict)
    for key, condition in zip(keys, conditions.split("\n"), strict=True):
        character_id = key & _NPC_MASK
        spots[character_id].update(dict.fromkeys(_spawns(key)))
        alternatives[character_id].update(dict.fromkeys(parse_condition(condition, card_id)))
    return tuple(
        DialogSource(
            character_id=character_id,
            name=localized_name(_LOC_CHARACTER, character_id, IndexKind.CHARACTER_NAME_KR),
            spots=tuple(spots[character_id]),
            alternatives=merged_alternatives(tuple(alternatives[character_id])),
        )
        for character_id in sorted(alternatives)
    )


def merged_alternatives(alternatives: tuple[tuple[Condition, ...], ...]) -> tuple[tuple[Condition, ...], ...]:
    """The alternatives with each two that differ only in opposite terms made one without the term.

    An NPC often has one option for a class and one for every other class that
    give the same card, so any class can have it.
    """
    for i, first in enumerate(alternatives):
        for j in range(i + 1, len(alternatives)):
            rest = _shared_terms(first, alternatives[j])
            if rest is not None:
                others = (*alternatives[:i], rest, *alternatives[i + 1 : j], *alternatives[j + 1 :])
                return merged_alternatives(tuple(dict.fromkeys(others)))
    return alternatives


def _shared_terms(first: tuple[Condition, ...], second: tuple[Condition, ...]) -> tuple[Condition, ...] | None:
    """`first` without the one term `second` has the opposite of, when all others are the same, else None."""
    for term in first:
        rest = tuple(other for other in first if other is not term)
        for opposite in filter(term.is_opposite_of, second):
            if set(rest) == {other for other in second if other is not opposite}:
                return rest
    return None


def givers_at(card_id: int, spot: Spot) -> tuple[DialogSource, ...]:
    """The NPCs at the spot that give the card, in a dialog or when talked to."""
    in_dialog = tuple(source for source in dialog_sources(card_id) if _is_at(source.spots, spot))
    characters = lookup(IndexKind.KNOWLEDGE_CHARACTERS, card_id)
    known = {source.character_id for source in in_dialog}
    talked_to = (
        DialogSource(character_id, localized_name(_LOC_CHARACTER, character_id, IndexKind.CHARACTER_NAME_KR), (spot,), ((),))
        for character_id in (characters if isinstance(characters, tuple) else ())
        if character_id not in known and _is_at(_character_spots(character_id), spot)
    )
    return (*in_dialog, *talked_to)


def _is_at(spots: tuple[Spot, ...], spot: Spot) -> bool:
    return any((x - spot[0]) ** 2 + (z - spot[1]) ** 2 <= _SAME_SPOT_CM**2 for x, z in spots)


def _character_spots(character_id: int) -> tuple[Spot, ...]:
    """Every spawn point of an NPC, whatever dialog it has there."""
    keys = (key for key in index_entries(IndexKind.DIALOG_SPAWN) if key & _NPC_MASK == character_id)
    return tuple(spot for key in keys for spot in _spawns(key))


def parse_condition(condition: str, card_id: int) -> tuple[tuple[Condition, ...], ...]:
    """The `<or>` parts of an option's condition, without the term that the card is not learned yet."""
    return tuple(tuple(_terms(part, card_id)) for part in _ALTERNATIVE.split(condition))


def _terms(part: str, card_id: int) -> Iterator[Condition]:
    for term in filter(None, map(str.strip, part.split(";"))):
        match = _TERM.fullmatch(term)
        numbers = _numbers(match[3]) if match else None
        if match is None or numbers is None:
            yield Condition("script", term)
            continue
        function = match[1] + match[2].lower()
        if function == "!getknowledge" and numbers == (card_id,):
            continue
        condition = _condition(function, numbers, match[4], int(match[5] or 0)) or Condition("script", term)
        yield replace(condition, ids=numbers)


def _condition(function: str, numbers: tuple[int, ...], sign: str | None, count: int) -> Condition | None:
    """The term as a condition the page has a text for, else None."""
    match function, numbers, sign:
        case "checkexplore", (node_key, -1), None:
            return Condition("notExplored", localized_name(_LOC_NODE, node_key, IndexKind.NODE_NAME_KR))
        case "getknowledge", (card_id,), None:
            return Condition("learned", localized_name(_LOC_CARD, card_id, IndexKind.KNOWLEDGE_CARD_NAME_KR))
        case "!getknowledge", (card_id,), None:
            return Condition("notLearned", localized_name(_LOC_CARD, card_id, IndexKind.KNOWLEDGE_CARD_NAME_KR))
        case "getintimacy", (character_id,), ">":
            return Condition("amity", localized_name(_LOC_CHARACTER, character_id, IndexKind.CHARACTER_NAME_KR), count)
        case "getlevel", (), ">":
            return Condition("level", count=count)
        case "clearquest", (chain_id, quest_id), None:
            return Condition("questDone", _quest_name(chain_id, quest_id))
        case "progressquest", (chain_id, quest_id), None:
            return Condition("questActive", _quest_name(chain_id, quest_id))
        case "!clearquest", (chain_id, quest_id), None:
            return Condition("questNotDone", _quest_name(chain_id, quest_id))
        case "!progressquest", (chain_id, quest_id), None:
            return Condition("questNotActive", _quest_name(chain_id, quest_id))
        case "checkquestcondition" | "!checkquestcondition", (chain_id, quest_id, step), None:
            objective = _quest_objective(chain_id, quest_id, step)
            kind = "objectiveNotDone" if function.startswith("!") else "objectiveDone"
            return Condition(kind, objective) if objective else None
        case "getitemcount", (item_id, 0), ">":
            return Condition("items", localized_name(_LOC_ITEM, item_id, IndexKind.ITEM_NAME_KR), count + 1)
        case "checkequipitem", (item_id, 0), None:
            return Condition("equipped", localized_name(_LOC_ITEM, item_id, IndexKind.ITEM_NAME_KR))
        case "checkridecharacter", (character_id,), None:
            return Condition("riding", localized_name(_LOC_CHARACTER, character_id, IndexKind.CHARACTER_NAME_KR))
        case "checkclass", (class_type,), None:
            return Condition("class", loc_text(_LOC_CLASS, class_type) or str(class_type))
        case "!checkclass", (class_type,), None:
            return Condition("notClass", loc_text(_LOC_CLASS, class_type) or str(class_type))
    return None


def _numbers(arguments: str) -> tuple[int, ...] | None:
    """The arguments as numbers, or None when one is not."""
    try:
        return tuple(int(argument) for argument in arguments.split(",")) if arguments.strip() else ()
    except ValueError:
        return None


def _hand_in_spawns(key: int) -> tuple[Spot, ...]:
    return _spawns(key, IndexKind.KNOWLEDGE_QUEST_SPAWN)


def _spawns(key: int, kind: IndexKind = IndexKind.DIALOG_SPAWN) -> tuple[Spot, ...]:
    flat = lookup(kind, key)
    return tuple(zip(flat[::2], flat[1::2], strict=True)) if isinstance(flat, tuple) else ()


def localized_name(loc_type: int, entity_id: int, korean_names: IndexKind) -> str:
    """The LOC name, else the Korean one, else the ID."""
    korean = lookup(korean_names, entity_id)
    return loc_text(loc_type, entity_id) or (korean if isinstance(korean, str) else "") or str(entity_id)


def _quest_name(chain_id: int, quest_id: int) -> str:
    return strip_pa_tags(loc_lookup(_LOC_QUEST, chain_id, quest_id)).strip() or f"{chain_id}/{quest_id}"


def _quest_objective(chain_id: int, quest_id: int, step: int) -> str:
    """The text of one objective of a quest, counted from 0, or '' without one.

    `checkquestcondition()` counts the terms of the quest's completion script,
    and each has its own objective text: true of every one of the 312 steps
    that knowledge dialogs ask for on client 3561.
    """
    text = strip_pa_tags(loc_lookup(_LOC_QUEST, chain_id, quest_id, 0, _LOC_QUEST_OBJECTIVES))
    objectives = [objective.strip() for objective in text.split(";") if objective.strip()]
    return objectives[step] if 0 <= step < len(objectives) else ""
