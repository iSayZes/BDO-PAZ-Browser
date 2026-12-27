"""Cell text of a character placed at a world position."""

from __future__ import annotations

from collections.abc import Sequence

from _common.character import character_name
from .instancefield_names import position_text


def character_position_text(entry: Sequence[float]) -> str:
    """A `[character_key, x, y, z]` entry as `28194 <name>: 427728, -1863, 8260`."""
    character_key, *position = entry
    key = int(character_key)
    return f"{' '.join(filter(None, (str(key), character_name(key))))}: {position_text(position)}"
