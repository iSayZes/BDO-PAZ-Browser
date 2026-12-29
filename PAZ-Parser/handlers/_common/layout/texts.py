"""The LOC texts of a table row: which keys hold the name and description of an item, a character and so on."""
from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass

from _common.buff import LOC_BUFF_DESCRIPTION
from _common.challenge import DESCRIPTION_SLOT, LOC_CHALLENGE, TITLE_SLOT, challenge_loc_key
from _common.character import LOC_CHARACTER_NAME
from _common.item_exchange import LOC_EXCHANGE, LOC_EXCHANGE_DESCRIPTION, LOC_EXCHANGE_NAME
from _common.item_key import LOC_ITEM_LEVEL_NAME, LOC_ITEM_NAME, split_item_key
from _common.knowledge import LOC_KNOWLEDGE, LOC_KNOWLEDGE_THEME
from _common.loc import LocKey
from _common.node import LOC_NODE_NAME
from _common.quest.quest import LOC_QUEST, split_packed_quest_id
from _common.skill import LOC_SKILL, split_skill_key
from _common.title import LOC_TITLE
from _common.town import LOC_TOWN_NAME

from .links import target_of


@dataclass(frozen=True)
class RowText:
    name: str
    key: LocKey


def _slots(str_type: int, *names: str) -> Callable[[int], list[RowText]]:
    """Texts under the row's ID, one `str_id4` after the other."""
    return lambda row_id: [RowText(name, (str_type, row_id, 0, 0, slot)) for slot, name in enumerate(names)]


def _item_texts(item_key: int) -> list[RowText]:
    item_id, level = split_item_key(item_key)
    texts = _slots(LOC_ITEM_NAME, "name", "description", "use_confirmation", "exchange_text")(item_id)
    if level:
        texts.insert(1, RowText("level_name", (LOC_ITEM_LEVEL_NAME, item_id, level, 0, 0)))
    return texts


def _skill_texts(skill_key: int) -> list[RowText]:
    return _slots(LOC_SKILL, "name", "description")(split_skill_key(skill_key)[0])


def _challenge_texts(challenge_key: int) -> list[RowText]:
    return [
        RowText(name, challenge_loc_key(challenge_key, slot))
        for name, slot in (("title", TITLE_SLOT), ("description", DESCRIPTION_SLOT))
    ]


def _exchange_texts(key: int) -> list[RowText]:
    return [
        RowText("name", (LOC_EXCHANGE, key, 0, 0, LOC_EXCHANGE_NAME)),
        RowText("description", (LOC_EXCHANGE, key, 0, 0, LOC_EXCHANGE_DESCRIPTION)),
    ]


def _quest_texts(packed_quest_id: int) -> list[RowText]:
    chain, quest = split_packed_quest_id(packed_quest_id)
    return [RowText(name, (LOC_QUEST, chain, quest, 0, slot)) for slot, name in enumerate(("title", "description", "npc_name", "objective"))]


_TEXTS: Mapping[str, Callable[[int], list[RowText]]] = {
    "item": _item_texts,
    "character": _slots(LOC_CHARACTER_NAME, "name", "title"),
    "skill": _skill_texts,
    "buff": _slots(LOC_BUFF_DESCRIPTION, "description"),
    "knowledge": _slots(LOC_KNOWLEDGE, "name", "description", "acquisition"),
    "theme": _slots(LOC_KNOWLEDGE_THEME, "name"),
    "node": _slots(LOC_NODE_NAME, "name", "category"),
    "region": _slots(LOC_TOWN_NAME, "name"),
    "title": _slots(LOC_TITLE, "name", "requirement"),
    "challenge": _challenge_texts,
    "exchange": _exchange_texts,
    "quest": _quest_texts,
}


def row_texts(file: str, row_id: int) -> list[RowText]:
    """The texts of the row `row_id` of the table named `file`; empty for a table without any."""
    target = target_of(file)
    return _TEXTS[target.kind](row_id) if target is not None and row_id > 0 else []
