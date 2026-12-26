"""Cell text of the battle royale tables in `battleroyale_tables.py`."""

from __future__ import annotations

from collections.abc import Sequence

from .oceansiege_names import siege_day_name
from .pvp_names import skill_text


_LIST_SEPARATOR = ", "


def day_time_text(entry: Sequence[int]) -> str:
    """A `[day, start_hour, end_hour]` entry as `Friday: 20 - 24`; an end past 24 is on the next day."""
    day, start_hour, end_hour = entry
    return f"{siege_day_name(day)}: {start_hour} - {end_hour}"


def skills_text(skill_nos: Sequence[int]) -> str:
    """`17051 <name>, 17052 <name>`: every skill of a list, in list order."""
    return _LIST_SEPARATOR.join(skill_text(skill_no) for skill_no in skill_nos)
