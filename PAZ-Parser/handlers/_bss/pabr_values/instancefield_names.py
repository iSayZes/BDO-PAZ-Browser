"""Cell text of the instance content options in `instancefield_tables.py`."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from _common.inline_text import decode_inline_text
from _common.quest.quest import quest_title

_LIST_SEPARATOR = ", "


def limited_quest_title(record: Mapping[str, Any]) -> str:
    """The LOC title of the row's `limited_quest_group` and `limited_quest_id`, or ''."""
    return quest_title(record["limited_quest_group"], record["limited_quest_id"])


def message_text(message: str) -> str:
    """The stored Korean message with its `\\n` escapes as line breaks."""
    return decode_inline_text(message)


def position_text(position: Sequence[float]) -> str:
    """A world position as `-88000, 5000, 120000`."""
    return _LIST_SEPARATOR.join(f"{value:.0f}" for value in position)


def rotation_text(rotation: Sequence[int]) -> str:
    """The rotation numbers up to the last one in use, `''` when every slot is 0."""
    used = max((slot for slot, number in enumerate(rotation, start=1) if number), default=0)
    return _LIST_SEPARATOR.join(str(number) for number in rotation[:used])
