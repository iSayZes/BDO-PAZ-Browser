"""The knowledge cards marked learned and their grades, kept in `knowledge_progress.json` in the Data Folder.

The file holds {"version": 1, "learned": [card ID, ...], "grades": {"<card ID>":
"S", ...}}. An ID the loaded client does not have stays in it, since a patch can
bring a card back. So does the grade of a card marked as not learned, for when
it is marked learned again.
"""

from __future__ import annotations

import logging
import threading
from collections.abc import Callable, Iterable, Mapping
from pathlib import Path

from user_json_file import UserJsonFile

FILE_VERSION = 1
# Lowest first: the card levels 1 to 5 (docs/file-formats/dbss/mentalcard_dbss.md, Knowledge Grades).
GRADES = ("C", "B", "A", "A+", "S")


class KnowledgeProgress:
    """The learned card IDs and the grades, saved on every change. Safe to call from any thread."""

    def __init__(self, path: Callable[[], Path]) -> None:
        self._file = UserJsonFile(path)
        self._lock = threading.Lock()
        self._learned, self._grades = self._load()

    def learned(self) -> frozenset[int]:
        return self._learned

    def grades(self) -> dict[int, str]:
        return dict(self._grades)

    def mark(self, card_ids: Iterable[int], is_learned: bool) -> bool:
        """Add or remove `card_ids`; False when the change could not be saved.

        A change that could not be saved still counts until the app closes.
        """
        changed = frozenset(card_ids)
        with self._lock:
            learned = self._learned | changed if is_learned else self._learned - changed
            return self._save(learned, self._grades)

    def set_grade(self, card_id: int, grade: str | None) -> bool:
        """Give a card a grade, which also marks it learned, or take the grade away with None."""
        with self._lock:
            grades = {key: value for key, value in self._grades.items() if key != card_id}
            if grade is None:
                return self._save(self._learned, grades)
            return self._save(self._learned | {card_id}, {**grades, card_id: grade})

    def add(self, learned: Iterable[int], grades: Mapping[int, str]) -> bool:
        """Add learned cards and grades. The higher of two grades of a card stays."""
        with self._lock:
            best = {
                card_id: max(filter(None, (self._grades.get(card_id), grades.get(card_id))), key=GRADES.index)
                for card_id in self._grades.keys() | grades.keys()
            }
            return self._save(self._learned.union(learned, grades), best)

    def _save(self, learned: frozenset[int], grades: dict[int, str]) -> bool:
        if learned == self._learned and grades == self._grades:
            return True
        self._learned, self._grades = learned, grades
        saved_grades = {str(card_id): grades[card_id] for card_id in sorted(grades)}
        return self._file.write({"version": FILE_VERSION, "learned": sorted(learned), "grades": saved_grades})

    def _load(self) -> tuple[frozenset[int], dict[int, str]]:
        data = self._file.read()
        if data is None:
            return frozenset(), {}
        ids = card_ids(data.get("learned")) if isinstance(data, dict) else None
        if ids is None:
            logging.warning("%s has no list of learned cards", self._file.path)
            self._file.set_aside()
            return frozenset(), {}
        return ids, imported_grades(data)


def imported_card_ids(data: object) -> frozenset[int] | None:
    """The learned IDs of a progress file, or None when `data` is not one.

    Reads this app's file (`learned`), the export of my older Knowledge
    Tracker site (`checked`) and a bare ID list, as that site kept in its
    `bdo-knowledge-checked` local storage key.
    """
    if isinstance(data, dict):
        return card_ids(data["learned"] if "learned" in data else data.get("checked"))
    return card_ids(data)


def imported_grades(data: object) -> dict[int, str]:
    """The grades of a progress file; pairs that are no card ID and grade are left out.

    This app's file maps IDs to grades. The Knowledge Tracker site exports
    [ID, grade] pairs.
    """
    grades = data.get("grades") if isinstance(data, dict) else None
    if isinstance(grades, dict):
        pairs = [(int(key), grade) for key, grade in grades.items() if key.isascii() and key.isdigit()]
    elif isinstance(grades, list):
        pairs = [tuple(pair) for pair in grades if isinstance(pair, list) and len(pair) == 2]
    else:
        return {}
    return {card_id: grade for card_id, grade in pairs if card_ids([card_id]) and grade in GRADES}


def card_ids(value: object) -> frozenset[int] | None:
    """The positive whole numbers of a list, or None when `value` is not a list."""
    if not isinstance(value, list):
        return None
    return frozenset(item for item in value if isinstance(item, int) and not isinstance(item, bool) and item > 0)
