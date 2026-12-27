"""The knowledge card lookup indexes (`_common/lookup_builders.py`), for the Knowledge view's tree."""

from __future__ import annotations

from .parser import parse_mentalcard_records


def build_knowledge_card_name_kr_index(data: bytes, offset_data: bytes) -> dict[int, str]:
    return {card.card_id: card.name_kr for card in parse_mentalcard_records(data, offset_data) if card.name_kr}


def build_knowledge_card_icon_index(data: bytes, offset_data: bytes) -> dict[int, str]:
    return {card.card_id: card.icon_path for card in parse_mentalcard_records(data, offset_data) if card.icon_path}


def build_knowledge_card_position_index(data: bytes, offset_data: bytes) -> dict[int, tuple[int, ...]]:
    """Card -> (x, y, z) in whole world cm; the all-zero "no position" cards are left out."""
    return {
        card.card_id: tuple(round(axis) for axis in card.position)
        for card in parse_mentalcard_records(data, offset_data)
        if any(card.position)
    }
