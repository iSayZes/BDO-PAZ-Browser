"""Fields that hold a key of another table: which table, and what the key is called.

`handlers/_layouts/links.json` lists the fields per target. A field is on it
when its name says so and its values are keys of the target in the client's
files (`format_docs/find_links.py`).

A quest is also stored as two u16 side by side, its chain and its number. Such
a pair is listed as `quest_chain_id+quest_id`, and its four bytes are the
packed quest ID, the key of `quest.dbss`.
"""
from __future__ import annotations

import json
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from functools import cache

from _common.buff import buff_label
from _common.challenge import challenge_name
from _common.character import character_name
from _common.item_exchange import exchange_name
from _common.item_key import item_level_name, item_name, split_item_key
from _common.knowledge import knowledge_name, theme_name
from _common.node import node_name
from _common.quest.quest import pack_quest_id, quest_title, split_packed_quest_id
from _common.skill import skill_name, split_skill_key
from _common.title import title_name
from _common.town import town_name

from .store import LAYOUTS_DIR, LINKS_FILE

# Between the two fields of a pair in `links.json`.
PAIR_SIGN = "+"


@dataclass(frozen=True)
class LinkTarget:
    kind: str
    # The table whose rows the key names.
    file: str
    name: Callable[[int], str]


def _item_name(item_key: int) -> str:
    item_id, level = split_item_key(item_key)
    return (item_level_name(item_id, level) if level else "") or item_name(item_id)


def _skill_name(skill_key: int) -> str:
    return skill_name(split_skill_key(skill_key)[0])


def _quest_name(packed_quest_id: int) -> str:
    """`3500/310 [Alchemy] A Small Favor`: quests go by chain and number, which the packed ID hides."""
    chain, quest = split_packed_quest_id(packed_quest_id)
    return f"{chain}/{quest} {quest_title(chain, quest)}".rstrip()


TARGETS: Mapping[str, LinkTarget] = {
    target.kind: target
    for target in (
        LinkTarget("item", "itemenchant.dbss", _item_name),
        LinkTarget("character", "characterstatic.dbss", character_name),
        LinkTarget("skill", "skilltype.dbss", _skill_name),
        LinkTarget("buff", "buff.dbss", buff_label),
        LinkTarget("knowledge", "mentalcard.dbss", knowledge_name),
        LinkTarget("theme", "mentaltheme.dbss", theme_name),
        LinkTarget("node", "exploration.bss", node_name),
        LinkTarget("region", "regioninfo.bss", town_name),
        LinkTarget("title", "title.dbss", title_name),
        LinkTarget("challenge", "challenge.dbss", challenge_name),
        LinkTarget("exchange", "itemexchangesource.bss", exchange_name),
        LinkTarget("quest", "quest.dbss", _quest_name),
    )
}


def link_of(file: str, field: str) -> LinkTarget | None:
    """The table the field `field` of the game file named `file` points to, or None."""
    kind = _kinds().get(file.lower(), {}).get(field)
    return TARGETS.get(kind) if kind is not None else None


def pair_of(file: str, field: str) -> tuple[LinkTarget, tuple[str, str]] | None:
    """The table a pair of fields points to and the two fields, when `field` is one of them."""
    for name, kind in _kinds().get(file.lower(), {}).items():
        first, sign, second = name.partition(PAIR_SIGN)
        if sign and field in (first, second) and kind in TARGETS:
            return TARGETS[kind], (first, second)
    return None


def pair_key(first: int, second: int) -> int:
    """The key the two numbers of a pair make up."""
    return pack_quest_id(first, second)


def pair_parts(key: int) -> tuple[int, int]:
    """The two numbers of the pair that holds `key`."""
    return split_packed_quest_id(key)


def target_of(file: str) -> LinkTarget | None:
    """The link target whose rows are those of the table `file`, or None."""
    return next((target for target in TARGETS.values() if target.file == file.lower()), None)


def linked_fields(kind: str) -> dict[str, tuple[str, ...]]:
    """File name -> the fields in it that hold a key of `kind`, a pair as `first+second`."""
    return {file: fields for file, kinds in _kinds().items() if (fields := tuple(f for f, k in kinds.items() if k == kind))}


@cache
def _kinds() -> Mapping[str, Mapping[str, str]]:
    """File name -> field -> link kind."""
    try:
        return json.loads((LAYOUTS_DIR / LINKS_FILE).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
