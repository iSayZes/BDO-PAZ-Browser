"""Matching file names against a search pattern: one path at a time, or every path of the client at once."""

from __future__ import annotations

import fnmatch
import re
from collections.abc import Callable, Iterable
from typing import NamedTuple

from bdo_models import PazEntry
from bdo_preview import table_path

from .bdo_api_helpers import _norm

_GLOB_CHARACTERS = ("*", "?", "[")
TABLE_EXTENSIONS = (".bss", ".dbss")


class FileSearchHits(NamedTuple):
    """Every match of one file search, kept while the page scrolls through them."""

    query: str
    # The entry list searched (`Api._visible_entries()`); another list means
    # a new folder, handler set or "Show only handled tables" setting.
    entries: list[PazEntry]
    paths: tuple[str, ...]


def folder_then_name(path: str) -> tuple[str, str]:
    """Sort key for a normalised PAZ path: its folder, then its file name,
    both ignoring case, so a folder's files stay together above its subfolders."""
    folder, _, name = path.lower().rpartition("/")
    return folder, name


class FileNameIndex:
    """The paths of one entry list, sorted and lower-cased once for every search over it."""

    def __init__(self, entries: list[PazEntry]) -> None:
        self.entries = entries
        self._paths = sorted((_norm(entry.internal_path) for entry in entries), key=folder_then_name)
        # Nearly every path is lower case already and shares its string.
        self._folded = [path if path.islower() else path.lower() for path in self._paths]
        self._other_names = _other_names(self._folded)

    def matches(self, pattern: str) -> tuple[str, ...]:
        """The paths `path_matcher(pattern)` accepts, by folder, then file name."""
        is_hit = _form_matcher(pattern)
        others = self._other_names
        if not others:
            return tuple([path for path, folded in zip(self._paths, self._folded) if is_hit(folded)])
        return tuple([
            path
            for path, folded in zip(self._paths, self._folded)
            if is_hit(folded) or (folded in others and is_hit(others[folded]))
        ])


def _other_names(folded_paths: Iterable[str]) -> dict[str, str]:
    """Lower-case path of each table a handler knows by another name -> the path with that name."""
    return {path: other for path in folded_paths if path.endswith(TABLE_EXTENSIONS) and (other := table_path(path)) != path}


def path_matcher(pattern: str) -> Callable[[str], bool]:
    """Test a normalised PAZ path against a search pattern, case-insensitively.

    A glob (containing *, ? or [) matches the full path or the file name
    alone; plain text matches anywhere in the path. A table also matches by
    the name its handler knows it by: `event*.bss` finds the NA copy
    `#na#eventmanagement.bss` (`paz/na_copy.py`), and `title.dbss` the
    `title.bss` of client 3569 (`paz/table_rename.py`).
    """
    is_hit = _form_matcher(pattern)

    def is_path_hit(path: str) -> bool:
        folded = path.lower()
        if is_hit(folded):
            return True
        other = table_path(folded)
        return other != folded and is_hit(other)

    return is_path_hit


def _form_matcher(pattern: str) -> Callable[[str], bool]:
    """`path_matcher` for a path that is lower case already, without the other names of a table."""
    query = _norm(pattern).lower()
    if not any(character in query for character in _GLOB_CHARACTERS):
        return lambda path: query in path

    is_match = re.compile(fnmatch.translate(query)).match
    if query.startswith("*"):
        # The leading * takes the folders too, so the full path covers the name.
        return lambda path: is_match(path) is not None
    return lambda path: is_match(path) is not None or is_match(path.rpartition("/")[2]) is not None
