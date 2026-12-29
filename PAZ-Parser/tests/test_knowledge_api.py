"""The Knowledge view's calls: import, bdocodex links and the card's row in the open table."""
from __future__ import annotations

import json
from collections.abc import Callable, Iterator
from pathlib import Path

import pytest

import api.bdo_api_knowledge as bdo_api_knowledge
from _common.lookup_index import IndexKind, init_index
from api.bdo_api import Api
from api.bdo_api_knowledge import BDOCODEX_LANGUAGES, CARD_TABLE, bdocodex_card_url, bdocodex_npc_url, bdocodex_quest_url
from api.bdo_languages import UI_LANGUAGES
from bdo_models import PazEntry
from bdo_preview import PreviewHandler
from knowledge_progress import KnowledgeProgress
from table_sort import TableSort

_PEOPLE = 1


class _Window:
    """Answers the file dialog with one path, or a cancel."""

    def __init__(self, picked: Path | None) -> None:
        self._picked = picked

    def create_file_dialog(self, *_: object, **__: object) -> tuple[str, ...] | None:
        return None if self._picked is None else (str(self._picked),)


class _Cards(PreviewHandler):
    def get_records(self, data: bytes, entry: PazEntry, companions: dict[str, bytes]) -> list[dict]:
        return [{"entry_id": 5}, {"entry_id": 9}, {"entry_id": 7}]

    def render_records_page(self, records: list[dict], page: int, page_size: int) -> str:
        return ""


@pytest.fixture
def make_api(tmp_path: Path) -> Iterator[Callable[[object], Api]]:
    """An Api with one theme of cards 30 and 31, whose dialog picks a file holding the given data."""
    init_index(IndexKind.KNOWLEDGE_THEME, {_PEOPLE: (0, 0, 0, 0, 0)})
    init_index(IndexKind.KNOWLEDGE_THEME_ENTRIES, {_PEOPLE: (30, 31)})

    def make(picked: object) -> Api:
        file = tmp_path / "picked.json"
        file.write_text(picked if isinstance(picked, str) else json.dumps(picked), encoding="utf-8")
        api = Api()
        api._window = _Window(None if picked is None else file)  # type: ignore[assignment]
        api._knowledge_progress = KnowledgeProgress(lambda: tmp_path / "progress.json")
        return api

    yield make
    init_index(IndexKind.KNOWLEDGE_THEME, None)
    init_index(IndexKind.KNOWLEDGE_THEME_ENTRIES, None)


def test_import_adds_to_the_learned_cards_and_counts_the_known_ones(make_api: Callable[[object], Api]) -> None:
    api = make_api({"checked": [30, 9_000_001], "grades": [[30, "S"]]})
    api.set_knowledge_learned([31], True)

    assert api.import_knowledge() == {
        "ok": True, "total": 2, "known": 1, "learned": [30, 31, 9_000_001], "grades": {"30": "S"},
    }


@pytest.mark.parametrize("picked", ["{not json", {"hidden": []}])
def test_a_file_without_progress_is_refused(make_api: Callable[[object], Api], picked: object) -> None:
    api = make_api(picked)

    result = api.import_knowledge()

    assert result["ok"] is False
    assert result["error"]
    assert api.get_knowledge()["learned"] == []


@pytest.mark.parametrize(("card_id", "grade"), [("30", "S"), (0, "S"), (30, "D"), (30, ["S"])])
def test_only_a_known_grade_of_a_card_is_saved(make_api: Callable[[object], Api], card_id: object, grade: object) -> None:
    api = make_api(None)

    assert api.set_knowledge_grade(card_id, grade) == {"ok": False}
    assert api.set_knowledge_grade(31, "A") == {"ok": True}
    assert (api.get_knowledge()["learned"], api.get_knowledge()["grades"]) == ([31], {"31": "A"})


def test_a_cancelled_import_is_no_error(make_api: Callable[[object], Api]) -> None:
    assert make_api(None).import_knowledge() == {"ok": False}


def test_every_ui_language_has_a_bdocodex_language() -> None:
    assert set(BDOCODEX_LANGUAGES) == {language.code for language in UI_LANGUAGES}
    assert bdocodex_card_url(30, "en") == "https://bdocodex.com/us/theme/30/"
    assert bdocodex_card_url(30, "de") == "https://bdocodex.com/de/theme/30/"
    assert bdocodex_quest_url(8000, 73, "de") == "https://bdocodex.com/de/quest/8000/73/"
    assert bdocodex_npc_url(47073, 1, "en") == "https://bdocodex.com/us/npc/47073/1/"
    assert bdocodex_npc_url(47073, 0, "en") == "https://bdocodex.com/us/npc/47073/"


@pytest.mark.parametrize("card_id", ["30", "/../x", 0, -1, True, None])
def test_only_an_id_opens_the_browser(monkeypatch: pytest.MonkeyPatch, card_id: object) -> None:
    opened: list[str] = []
    monkeypatch.setattr(bdo_api_knowledge.webbrowser, "open", opened.append)

    Api().open_bdocodex_card(card_id)  # type: ignore[arg-type]
    Api().open_bdocodex_quest(1, card_id)  # type: ignore[arg-type]
    Api().open_bdocodex_quest(card_id, 1)  # type: ignore[arg-type]
    Api().open_bdocodex_npc(card_id, 1)  # type: ignore[arg-type]

    assert opened == []


def test_a_card_row_follows_the_open_tables_sort() -> None:
    api = Api()
    assert api.get_knowledge_card_row(7) is None

    api._cached_path = CARD_TABLE
    api._cached_handler = _Cards()
    api._cached_entry = PazEntry("a.paz", CARD_TABLE, 0, 1, 1, 0, 0)
    api._cached_data = b"x"
    assert api.get_knowledge_card_row(7) == 2

    api._cached_sort = TableSort.parse("entry_id", "asc")
    assert api.get_knowledge_card_row(7) == 1
    assert api.get_knowledge_card_row(8) is None
