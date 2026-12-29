from __future__ import annotations

from typing import TypedDict


class TitleRecord(TypedDict):
    contents_group_count: int
    # Contents group keys as the client's string hash of their decimal text.
    contents_group_hashes: list[int]
    title_id: int
    title_text_kr: str
    requirement_text_kr: str
    # The title names itself in PAColor tags ("MASTER ..." gradients).
    is_styled_title: bool
    # What gives the title. Every client file stores 0 in all but the category.
    title_type: int
    category_id: int
    parameter_1: int
    parameter_2: int
    parameter_3: int
    need_key: int
    need_count: int
    # Seconds until the title expires, 0 for never.
    acquired_expiration_date: int
    apply_expiration_date: int
    title_color_argb: str
    title_color_css: str
    title_effect_name: str
