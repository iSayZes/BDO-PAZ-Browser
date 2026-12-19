"""Text of an action's transitions: the target action, then the Extra Conditions of its record.

A quest condition reads `Quest <title> (21117, 1) state == 4`. The quest
states stay numbers: the doc names only some of them
(docs/file-formats/other/actionchart_paac.md, Extra Condition).
"""

from __future__ import annotations

from collections.abc import Mapping

from _common.html import e
from _common.quest.quest import quest_title, split_packed_quest_id
from ..conditions import QUEST_IN_PROGRESS_KIND, QUEST_STATE_KIND, operator_text


def quest_text(packed_quest_id: int) -> str:
    """`Title (21117, 1)` by quest chain and quest, or the IDs alone."""
    chain_id, quest_id = split_packed_quest_id(packed_quest_id)
    ids = f"({chain_id}, {quest_id})"
    title = quest_title(chain_id, quest_id)
    return f"{title} {ids}" if title else ids


def condition_text(condition: dict, strings: Mapping[str, str]) -> str:
    """One Extra Condition. A kind without a meaning in the doc shows its raw fields."""
    kind = condition["kind"]
    if kind == QUEST_STATE_KIND:
        return strings["questState"].format(
            quest=quest_text(condition["operand"]),
            operator=operator_text(condition["operator"]),
            value=condition["value"],
        )
    if kind == QUEST_IN_PROGRESS_KIND:
        return strings["questInProgress"].format(quest=quest_text(condition["operand"]))
    return f"0x{kind:02X}({condition['operand']}, {condition['operator']}, {condition['value']})"


def transition_text(transition: dict, strings: Mapping[str, str]) -> str:
    """`HIDE: Quest ... state == 4` as escaped HTML, or the target alone when its record has no Extra Condition."""
    conditions = [
        condition_text(condition, strings)
        for condition_set in transition["sets"]
        for condition in condition_set["extra_condition_list"]
    ]
    target = transition["target_action"] or "-"
    return e(f"{target}: {', '.join(conditions)}" if conditions else target)
