from __future__ import annotations

from typing import TypedDict


class TitleBuffRecord(TypedDict):
    tier_id: int
    offset: int
    required_titles: int
    skill_level: int
    skill_no: int
    label_kr: str
    effect_kr: str
