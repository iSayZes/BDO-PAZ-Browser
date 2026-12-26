"""The knowledge cards marked learned, kept in `knowledge_progress.json` in the Data Folder.

The file holds {"version": 1, "learned": [card ID, ...]}. An ID the loaded
client does not have stays in it, since a patch can bring a card back.
"""

from __future__ import annotations

import logging
import threading
from collections.abc import Callable, Iterable
from pathlib import Path

from user_json_file import UserJsonFile

FILE_VERSION = 1


class KnowledgeProgress:
    """The learned card IDs, saved on every change. Safe to call from any thread."""

    def __init__(self, path: Callable[[], Path]) -> None:
        self._file = UserJsonFile(path)
        self._lock = threading.Lock()
        self._learned = self._load()

    def learned(self) -> frozenset[int]:
        return self._learned

    def mark(self, card_ids: Iterable[int], is_learned: bool) -> bool:
        """Add or remove `card_ids`; False when the change could not be saved.

        A change that could not be saved still counts until the app closes.
        """
        changed = frozenset(card_ids)
        with self._lock:
            learned = self._learned | changed if is_learned else self._learned - changed
            if learned == self._learned:
                return True
            self._learned = learned
            return self._file.write({"version": FILE_VERSION, "learned": sorted(learned)})

    def _load(self) -> frozenset[int]:
        data = self._file.read()
        if data is None:
            return frozenset()
        ids = card_ids(data.get("learned")) if isinstance(data, dict) else None
        if ids is None:
            logging.warning("%s has no list of learned cards", self._file.path)
            self._file.set_aside()
            return frozenset()
        return ids


def imported_card_ids(data: object) -> frozenset[int] | None:
    """The learned IDs of a progress file, or None when `data` is not one.

    Reads this app's file (`learned`), the export of my older Knowledge
    Tracker site (`checked`) and a bare ID list, as that site kept in its
    `bdo-knowledge-checked` local storage key.
    """
    if isinstance(data, dict):
        return card_ids(data["learned"] if "learned" in data else data.get("checked"))
    return card_ids(data)


def card_ids(value: object) -> frozenset[int] | None:
    """The positive whole numbers of a list, or None when `value` is not a list."""
    if not isinstance(value, list):
        return None
    return frozenset(item for item in value if isinstance(item, int) and not isinstance(item, bool) and item > 0)
