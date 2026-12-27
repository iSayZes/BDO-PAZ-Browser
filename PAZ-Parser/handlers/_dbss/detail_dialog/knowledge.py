"""The knowledge cards that NPC dialogs give, for the `KNOWLEDGE_DIALOG*` lookup indexes.

A dialog option gives a card with `Pushknowledge(<card>, <n>);` in its action,
and shows only while its condition holds (`!getknowledge(3284);`).
"""

from __future__ import annotations

import re
from collections.abc import Iterator

from .parser import parse_detail_dialog_records

# Spelled PushKnowledge, Pushknowledge and pushknowledge.
_PUSH_KNOWLEDGE = re.compile(r"pushknowledge\(\s*(\d+)", re.IGNORECASE)


def _offers(data: bytes, offset_data: bytes) -> Iterator[tuple[int, int, str]]:
    """(card, dialog key, condition on one line) of every option that gives a card, by dialog key."""
    for record in sorted(parse_detail_dialog_records(data, offset_data), key=lambda record: record.key):
        for option in record.options:
            for card_id in _PUSH_KNOWLEDGE.findall(option.action):
                yield int(card_id), record.key, " ".join(option.condition.split())


def build_knowledge_dialog_index(data: bytes, offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Card -> the key of the dialog of each option that gives it; a dialog with two such options is there twice."""
    keys: dict[int, tuple[int, ...]] = {}
    for card_id, key, _condition in _offers(data, offset_data):
        keys[card_id] = (*keys.get(card_id, ()), key)
    return keys


def build_knowledge_dialog_condition_index(data: bytes, offset_data: bytes) -> dict[int, str]:
    """Card -> the condition of each of those options, one per line, in the same order."""
    conditions: dict[int, list[str]] = {}
    for card_id, _key, condition in _offers(data, offset_data):
        conditions.setdefault(card_id, []).append(condition)
    return {card_id: "\n".join(lines) for card_id, lines in conditions.items()}
