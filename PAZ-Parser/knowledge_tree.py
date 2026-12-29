"""The Knowledge view's tree: themes with their child themes, cards and energy.

It comes from the `KNOWLEDGE_*` lookup indexes, built from `mentaltheme.dbss`
and `mentalcard.dbss`. The roots, their colours and the order of child themes
before cards are those of the game's Knowledge window
(`panel_knowledge_main.luac`). A theme with no card at or below it is left out.

Names follow `_common/knowledge.py`, which the core may not import
(`handler_api.py`): LOC type 9 for a theme and 34 for a card in the loaded
language, the Korean name of the table when LOC has none.
"""

from __future__ import annotations

from dataclasses import dataclass

from _common.lookup_index import IndexKind, LookupValue, is_index_loaded, lookup
from knowledge_sources import Spot, card_spots, localized_name

# LOC types of the names, as `_common/knowledge.py` LOC_KNOWLEDGE_THEME and LOC_KNOWLEDGE.
_LOC_THEME = 9
_LOC_CARD = 34

# The window lists the top themes that have a colour in its `circularColorValue`.
ROOT_COLORS: dict[int, str] = {
    1: "#f4d35d",
    5001: "#387f14",
    5020: "#3e5cff",
    10001: "#00c2ea",
    20001: "#bcf44b",
    25001: "#844be3",
    30001: "#da0000",
    31300: "#f570a1",
    31310: "#25c28b",
}
# "People of the Black Desert" and "First Mate": the window does not show them
# (checked in game 2026-10-13), and no field of the table marks them
# (docs/file-formats/dbss/mentaltheme_dbss.md).
HIDDEN_THEMES = frozenset({19, 33})


@dataclass(frozen=True)
class EnergyTier:
    """`energy` in total once `need` of the theme's own cards are learned."""

    need: int
    energy: int


@dataclass(frozen=True)
class KnowledgeCard:
    card_id: int
    name: str
    icon: str
    # World x and z in cm of every place it can be had at (`knowledge_sources.py`).
    spots: tuple[Spot, ...]

    def to_dict(self) -> dict:
        return {
            "id": self.card_id,
            "name": self.name,
            "icon": self.icon,
            "spots": [list(spot) for spot in self.spots],
        }


@dataclass(frozen=True)
class KnowledgeTheme:
    theme_id: int
    name: str
    # Ascending; the last one's energy is all the theme gives.
    tiers: tuple[EnergyTier, ...]
    children: tuple[KnowledgeTheme, ...]
    cards: tuple[KnowledgeCard, ...]
    # Whether its own cards get a grade (`knowledge_progress.py` GRADES).
    is_graded: bool = False
    # The window's colour of a root theme, else None.
    color: str | None = None

    def to_dict(self) -> dict:
        return {
            "id": self.theme_id,
            "name": self.name,
            "color": self.color,
            "isGraded": self.is_graded,
            "tiers": [{"need": tier.need, "energy": tier.energy} for tier in self.tiers],
            "children": [child.to_dict() for child in self.children],
            "cards": [card.to_dict() for card in self.cards],
        }

    def card_ids(self) -> frozenset[int]:
        """Every card at or below the theme."""
        own = frozenset(card.card_id for card in self.cards)
        return own.union(*(child.card_ids() for child in self.children))


def knowledge_tree() -> tuple[KnowledgeTheme, ...]:
    """The root themes the loaded client has cards for; empty when the indexes are not loaded."""
    if not is_index_loaded(IndexKind.KNOWLEDGE_THEME):
        return ()
    spots = card_spots()
    roots = (_theme(theme_id, spots, color) for theme_id, color in ROOT_COLORS.items())
    return tuple(root for root in roots if root is not None)


def energy_tiers(theme: tuple[int, ...], card_count: int) -> tuple[EnergyTier, ...]:
    """The tiers of a `KNOWLEDGE_THEME` value that `card_count` cards can reach.

    A tier with no energy, no needed count or more needed cards than the theme
    has gives nothing: theme 15000 asks 13 cards of its 3. The second tier is
    the theme's total, not an amount on top of the first.
    """
    _parent, energy_1, need_1, energy_2, need_2 = theme
    tiers = {need: energy for need, energy in ((need_1, energy_1), (need_2, energy_2)) if energy and 0 < need <= card_count}
    return tuple(EnergyTier(need, tiers[need]) for need in sorted(tiers))


def _theme(theme_id: int, spots: dict[int, tuple[Spot, ...]], color: str | None = None) -> KnowledgeTheme | None:
    """The theme with everything below it, or None when it is unknown, hidden or holds no card."""
    value = lookup(IndexKind.KNOWLEDGE_THEME, theme_id)
    if theme_id in HIDDEN_THEMES or not isinstance(value, tuple) or len(value) != 5:
        return None
    children = tuple(
        child
        for child_id in _ids(lookup(IndexKind.KNOWLEDGE_THEME_CHILDREN, theme_id))
        if (child := _theme(child_id, spots)) is not None
    )
    cards = tuple(_card(card_id, spots.get(card_id, ())) for card_id in _ids(lookup(IndexKind.KNOWLEDGE_THEME_ENTRIES, theme_id)))
    if not children and not cards:
        return None
    return KnowledgeTheme(
        theme_id=theme_id,
        name=localized_name(_LOC_THEME, theme_id, IndexKind.KNOWLEDGE_THEME_NAME_KR),
        tiers=energy_tiers(value, len(cards)),
        children=children,
        cards=cards,
        is_graded=lookup(IndexKind.KNOWLEDGE_THEME_GRADED, theme_id) == 1,
        color=color,
    )


def _card(card_id: int, spots: tuple[Spot, ...]) -> KnowledgeCard:
    icon = lookup(IndexKind.KNOWLEDGE_CARD_ICON, card_id)
    return KnowledgeCard(
        card_id=card_id,
        name=localized_name(_LOC_CARD, card_id, IndexKind.KNOWLEDGE_CARD_NAME_KR),
        icon=icon if isinstance(icon, str) else "",
        spots=spots,
    )


def _ids(value: LookupValue | None) -> tuple[int, ...]:
    return value if isinstance(value, tuple) else ()
