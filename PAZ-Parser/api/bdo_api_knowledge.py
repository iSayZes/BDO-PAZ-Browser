"""The Knowledge view: its tree, the learned cards and one card's details (KnowledgeMixin)."""

from __future__ import annotations

import json
import logging
import webbrowser
from pathlib import Path

import webview

from _common.loc import loc_tagged
from _common.pa_text import pa_html, pa_key
from bdo_models import PazEntry
from bdo_preview import PreviewHandler, get_handler
from knowledge_progress import card_ids, imported_card_ids
from knowledge_sources import dialog_sources, givers_at
from knowledge_tree import knowledge_tree
from app_log import logged_error
from ui_text import ui_text

from .bdo_api_state import ApiState
from .bdo_config import load_config

CARD_TABLE = "gamecommondata/binary/mentalcard.dbss"
_CARD_KEY = "entry_id"
# LOC type and sub-field of a card's "how to obtain" text (`_dbss/mentalcard/handler.py`).
_LOC_CARD = 34
_LOC_OBTAIN = 2
# Where a card's place on the map comes from; the page shows `map.knowledge.origin.<origin>`.
_ORIGIN_CLIENT = "client"
# UI language -> the language folder of bdocodex.com, checked on a card's page.
BDOCODEX_LANGUAGES = {"en": "us", "de": "de", "fr": "fr", "sp": "sp", "ru": "ru", "kr": "kr"}
_BDOCODEX_DEFAULT = "us"


def bdocodex_card_url(card_id: int, language: str) -> str:
    """The card's page on bdocodex.com, which files knowledge cards under `theme`."""
    return f"https://bdocodex.com/{BDOCODEX_LANGUAGES.get(language, _BDOCODEX_DEFAULT)}/theme/{card_id}/"


class KnowledgeMixin(ApiState):
    def get_knowledge(self) -> dict:
        """{"themes": the root themes (`knowledge_tree.py`), "learned": card IDs}.

        `learned` also holds the IDs this client does not have.
        """
        self._mark_activity()
        # The names need LOC, the tree the lookup indexes.
        self._wait_for_folder_text()
        return {
            "themes": [theme.to_dict() for theme in knowledge_tree()],
            "learned": sorted(self._knowledge_progress.learned()),
        }

    def set_knowledge_learned(self, ids: object, is_learned: bool) -> dict:
        """Mark cards learned or not and save it; {"ok": False} when it could not be saved."""
        self._mark_activity()
        return {"ok": self._knowledge_progress.mark(card_ids(ids) or frozenset(), is_learned is True)}

    def import_knowledge(self) -> dict:
        """Ask for a progress file and add its learned cards; none is ever removed.

        {"ok": True, "total", "known", "learned"}: the IDs in the file, how many
        of them this client has, and every learned ID now. {"ok": False} alone
        when the dialog was cancelled, with "error" when the file can't be used.
        """
        if self._window is None:
            return {"ok": False, "error": ui_text("errors.windowNotInitialized")}
        picked = self._window.create_file_dialog(webview.FileDialog.OPEN, file_types=("JSON (*.json;*.txt)",))
        if not picked:
            return {"ok": False}
        path = Path(picked[0])
        try:
            ids = imported_card_ids(json.loads(path.read_text(encoding="utf-8-sig")))
        except OSError as ex:
            return {"ok": False, "error": logged_error(f"Cannot import knowledge from {path}", ex)}
        except ValueError as ex:
            message = ui_text("errors.notJson", name=path.name)
            return {"ok": False, "error": logged_error(f"Cannot import knowledge from {path}", ex, message)}
        if ids is None:
            return {"ok": False, "error": ui_text("errors.notKnowledgeProgress")}

        self._wait_for_folder_text()
        known = frozenset().union(*(theme.card_ids() for theme in knowledge_tree()))
        if not self._knowledge_progress.mark(ids, True):
            return {"ok": False, "error": ui_text("errors.knowledgeNotSaved")}
        return {
            "ok": True,
            "total": len(ids),
            "known": len(ids & known),
            "learned": sorted(self._knowledge_progress.learned()),
        }

    def get_knowledge_card(self, card_id: int) -> dict:
        """One card's details from its `mentalcard.dbss` record, or {"error"}."""
        self._mark_activity()
        self._wait_for_folder_text()
        try:
            record = self._knowledge_record(card_id)
        except Exception as ex:
            return {"error": logged_error(f"Cannot read knowledge card {card_id}", ex)}
        if record is None:
            return {"error": ui_text("errors.entryNotFound")}
        return {
            "id": record[_CARD_KEY],
            "name": record["entry_name"],
            "icon": record["icon_path"],
            "descriptionHtml": pa_html(record[pa_key("description")]),
            "obtainHtml": pa_html(record[pa_key("obtain")]),
            "learnedFrom": record["learned_from"],
            "learnedFromItems": record["learned_from_items"],
            "dialogs": [source.to_dict() for source in dialog_sources(card_id)],
            "interest": record["interest"],
            "minFavor": record["min_favor"],
            "maxFavor": record["max_favor"],
            "combo": record["combo_text"],
            "position": record["position_text"],
            "source": CARD_TABLE,
        }

    def get_knowledge_spot(self, x: int, z: int, ids: object) -> dict:
        """{"<card ID>": {"origin", "obtainHtml", "givers"}} of the cards at one spot of the map."""
        self._mark_activity()
        self._wait_for_folder_text()
        return {
            str(card_id): {
                "origin": _ORIGIN_CLIENT,
                "obtainHtml": pa_html(loc_tagged(_LOC_CARD, card_id, _LOC_OBTAIN)),
                "givers": [source.to_dict() for source in givers_at(card_id, (x, z))],
            }
            for card_id in card_ids(ids) or ()
        }

    def get_knowledge_card_row(self, card_id: int) -> int | None:
        """Where the card is in the open `mentalcard.dbss` table under its sort; None when it is not open."""
        handler, entry, data = self._cached_handler, self._cached_entry, self._cached_data
        if handler is None or entry is None or data is None or self._cached_path != CARD_TABLE:
            return None
        records = handler.all_records(data, entry, self._cached_companions)
        row = next((i for i, record in enumerate(records) if record[_CARD_KEY] == card_id), None)
        if row is None or self._cached_sort is None:
            return row
        order = handler.sorted_order(data, entry, self._cached_companions, self._cached_sort)
        return list(order).index(row)

    def open_bdocodex_card(self, card_id: int) -> None:
        """Open the card's bdocodex.com page, in the UI language, in the system browser."""
        if isinstance(card_id, int) and not isinstance(card_id, bool) and card_id > 0:
            webbrowser.open(bdocodex_card_url(card_id, load_config().get("language", "en")))

    def _knowledge_record(self, card_id: int) -> dict | None:
        entry, handler = self._card_table()
        data = self.read_entry(entry.internal_path)
        records = handler.all_records(data, entry, self._load_companions_parallel(handler, entry))
        self._recent_tables.viewed(handler)
        return next((record for record in records if record[_CARD_KEY] == card_id), None)

    def _card_table(self) -> tuple[PazEntry, PreviewHandler]:
        entry = self.get_entry(CARD_TABLE)
        if entry is None:
            raise FileNotFoundError(CARD_TABLE)
        path = Path(CARD_TABLE)
        return entry, get_handler(path.name, path.suffix)
