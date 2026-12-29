"""Client names for the enhancement difficulty and the window an item opens.

itemenchant.dbss and itemenchantbackend.dbss both store the two fields, and
their views show the same text.
"""

from __future__ import annotations

from _common.enum_name import enum_name
from .connect_ui import CONNECT_UI_NAMES, NO_CONNECT_UI
from .enchant_difficulty import ENCHANT_DIFFICULTY_NAMES, NO_ENCHANT_DIFFICULTY


def _enum_text(names: tuple[str, ...], value: int) -> str:
    """`4 DyePalette`, or the bare value outside the enum."""
    name = enum_name(names, value)
    return name if name == str(value) else f"{value} {name}"


def back_part_fields(record: dict) -> dict:
    """The enhancement difficulty and the window the item opens, with their client names.

    None for "no difficulty" and "no window" so they sort last and export empty.
    """
    difficulty, connect_ui = record["enchant_difficulty"], record["connect_ui"]
    has_difficulty, has_window = difficulty != NO_ENCHANT_DIFFICULTY, connect_ui != NO_CONNECT_UI
    return {
        "enchant_difficulty": difficulty if has_difficulty else None,
        "enchant_difficulty_text": _enum_text(ENCHANT_DIFFICULTY_NAMES, difficulty) if has_difficulty else "",
        "connect_ui": connect_ui if has_window else None,
        "connect_ui_text": _enum_text(CONNECT_UI_NAMES, connect_ui) if has_window else "",
    }
