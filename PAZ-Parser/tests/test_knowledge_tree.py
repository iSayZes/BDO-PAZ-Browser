from __future__ import annotations

from collections.abc import Iterator

import pytest

from _common.lookup_builders import INDEX_SPECS
from _common.lookup_index import IndexKind, LookupValue, init_index
from knowledge_tree import HIDDEN_THEMES, ROOT_COLORS, EnergyTier, KnowledgeTheme, energy_tiers, knowledge_tree
from tests.fixtures import load_binary_fixture

_KINDS = tuple(kind for kind in IndexKind if kind.value.startswith(("knowledge_theme", "knowledge_card")))
_PEOPLE = 1
_ECOLOGY = 10001
_TRADE = 31310
_NO_ENERGY = (0, 0, 0, 0)


@pytest.fixture
def indexes() -> Iterator[None]:
    yield
    for kind in _KINDS:
        init_index(kind, None)


@pytest.fixture(scope="module")
def client_indexes() -> dict[IndexKind, dict[int, LookupValue]]:
    """The indexes as built from the installed client's tables."""
    return {
        spec.kind: dict(spec.build(*(load_binary_fixture(path.rsplit("/", 1)[-1]) for path in spec.sources)))
        for spec in INDEX_SPECS
        if spec.kind in _KINDS
    }


def _install(themes: dict[int, tuple[int, ...]], entries: dict, children: dict) -> None:
    init_index(IndexKind.KNOWLEDGE_THEME, themes)
    init_index(IndexKind.KNOWLEDGE_THEME_ENTRIES, entries)
    init_index(IndexKind.KNOWLEDGE_THEME_CHILDREN, children)


def _all_themes(roots: tuple[KnowledgeTheme, ...]) -> list[KnowledgeTheme]:
    return [theme for root in roots for theme in (root, *_all_themes(root.children))]


# IDs no client has, so LOC never names them, loaded or not.
def test_the_tree_joins_themes_cards_names_icons_and_positions(indexes: None) -> None:
    _install({_PEOPLE: (0, *_NO_ENERGY), 60001: (_PEOPLE, 1, 1, 2, 2)}, {60001: (9_000_002, 9_000_001)}, {_PEOPLE: (60001,)})
    init_index(IndexKind.KNOWLEDGE_THEME_NAME_KR, {60001: "주제"})
    init_index(IndexKind.KNOWLEDGE_CARD_NAME_KR, {9_000_002: "지식"})
    init_index(IndexKind.KNOWLEDGE_CARD_ICON, {9_000_002: "ui_texture/a.dds"})
    init_index(IndexKind.KNOWLEDGE_CARD_POSITION, {9_000_001: (1, 2, 3)})

    (root,) = knowledge_tree()
    (theme,) = root.children

    assert (root.theme_id, root.color) == (_PEOPLE, ROOT_COLORS[_PEOPLE])
    assert (theme.name, theme.color, theme.tiers) == ("주제", None, (EnergyTier(1, 1), EnergyTier(2, 2)))
    # Stored order; a card without any name shows its ID.
    assert [(card.name, card.icon, card.spots) for card in theme.cards] == [
        ("지식", "ui_texture/a.dds", ()),
        ("9000001", "", ((1, 3),)),
    ]
    assert root.card_ids() == {9_000_001, 9_000_002}


def test_hidden_empty_and_uncoloured_themes_are_left_out(indexes: None) -> None:
    hidden = min(HIDDEN_THEMES)
    uncoloured = 60009
    _install(
        {key: (0, *_NO_ENERGY) for key in (_PEOPLE, hidden, 60001, 60002, uncoloured)},
        {hidden: (9_000_001,), 60002: (9_000_002,), uncoloured: (9_000_003,)},
        {_PEOPLE: (hidden, 60001, 60002)},
    )

    assert [theme.theme_id for theme in _all_themes(knowledge_tree())] == [_PEOPLE, 60002]


def test_no_tree_without_the_indexes(indexes: None) -> None:
    init_index(IndexKind.KNOWLEDGE_THEME, None)

    assert knowledge_tree() == ()


@pytest.mark.parametrize(
    ("value", "card_count", "expected"),
    [
        ((1, 5, 2, 13), 13, (EnergyTier(5, 1), EnergyTier(13, 2))),
        ((2, 3, 2, 13), 3, (EnergyTier(3, 2),)),
        ((1, 0, 0, 0), 15, ()),
        ((0, 0, 0, 10), 12, ()),
    ],
    ids=["both", "second-needs-more-cards", "no-needed-count", "no-energy"],
)
def test_only_reachable_tiers_count(value: tuple[int, ...], card_count: int, expected: tuple[EnergyTier, ...]) -> None:
    assert energy_tiers((0, *value), card_count) == expected


def test_client_tree_has_every_root_and_no_card_twice(
    indexes: None, client_indexes: dict[IndexKind, dict[int, LookupValue]]
) -> None:
    for kind, index in client_indexes.items():
        init_index(kind, index)

    roots = knowledge_tree()
    themes = _all_themes(roots)
    cards = [card.card_id for theme in themes for card in theme.cards]

    assert [root.theme_id for root in roots] == list(ROOT_COLORS)
    assert len(cards) == len(set(cards))
    assert not HIDDEN_THEMES & {theme.theme_id for theme in themes}


def test_only_ecology_and_trade_themes_have_grades(
    indexes: None, client_indexes: dict[IndexKind, dict[int, LookupValue]]
) -> None:
    for kind, index in client_indexes.items():
        init_index(kind, index)

    graded = {root.theme_id for root in knowledge_tree() for theme in _all_themes((root,)) if theme.is_graded}

    assert graded == {_ECOLOGY, _TRADE}


def test_hidden_themes_are_still_children_of_people(client_indexes: dict[IndexKind, dict[int, LookupValue]]) -> None:
    """When this fails after a patch, check in game whether the window still leaves them out."""
    children = client_indexes[IndexKind.KNOWLEDGE_THEME_CHILDREN][_PEOPLE]

    assert isinstance(children, tuple)
    assert HIDDEN_THEMES <= set(children)
