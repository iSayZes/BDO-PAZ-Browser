"""The knowledge theme lookup indexes (`_common/lookup_builders.py`), for the Knowledge view's tree."""

from __future__ import annotations

from .model import MentalThemeRecord
from .parser import parse_mentaltheme_records


def _ids(joined: str) -> tuple[int, ...]:
    """The IDs of a record's comma-separated `entry_ids` or `child_ids`."""
    return tuple(int(part) for part in joined.split(",") if part.strip())


def _themes(data: bytes, offset_data: bytes) -> list[MentalThemeRecord]:
    return parse_mentaltheme_records(data, offset_data)


def build_knowledge_theme_index(data: bytes, offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Theme -> (parent_id, increase_wp, need_count, increase_wp_2, need_count_2)."""
    return {
        theme["theme_id"]: (
            theme["parent_id"],
            theme["increase_wp"],
            theme["need_count"],
            theme["increase_wp_2"],
            theme["need_count_2"],
        )
        for theme in _themes(data, offset_data)
    }


def build_knowledge_theme_entries_index(data: bytes, offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Theme -> its card IDs in stored order, which the Knowledge window lists them in."""
    return {theme["theme_id"]: _ids(theme["entry_ids"]) for theme in _themes(data, offset_data) if theme["entry_ids"]}


def build_knowledge_theme_children_index(data: bytes, offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Theme -> its child theme IDs in stored order."""
    return {theme["theme_id"]: _ids(theme["child_ids"]) for theme in _themes(data, offset_data) if theme["child_ids"]}


def build_knowledge_theme_graded_index(data: bytes, offset_data: bytes) -> dict[int, int]:
    """1 for each theme whose cards get a grade."""
    return {theme["theme_id"]: 1 for theme in _themes(data, offset_data) if theme["is_copy_right_able"]}


def build_knowledge_theme_name_kr_index(data: bytes, offset_data: bytes) -> dict[int, str]:
    return {theme["theme_id"]: theme["name_kr"] for theme in _themes(data, offset_data) if theme["name_kr"]}
