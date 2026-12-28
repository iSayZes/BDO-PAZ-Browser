"""The row list of the Edit tab: a page of rows with key and name, filtered by a search."""
from __future__ import annotations

from collections.abc import Iterable, Sequence
from dataclasses import dataclass

from _common.layout.links import LinkTarget, link_of, target_of
from _common.layout.row_edit import RowFormat, value_text
from _common.layout.tree import is_string, leaves

from .draft import RowId, TableDraft

# Tables up to this many rows are also searched by the names the rows show.
_MAX_NAMED_ROWS = 5000
_NAME_LENGTH = 80


@dataclass(frozen=True)
class RowPage:
    rows: list[dict]
    # Rows that match, on all pages.
    total: int


def row_page(draft: TableDraft, section: str, query: str, changed_only: bool, offset: int, limit: int) -> RowPage:
    rows: Iterable[RowId] = draft.row_ids(section)
    if changed_only:
        rows = [row for row in rows if draft.status(section, row)]
    names = _Names(draft, section)
    query = query.strip()
    if query:
        rows = _matching(draft, section, names, list(rows), query)
    found = list(rows)
    page = [
        {"id": row, "key": names.key_text(row), "name": names.name(row), "status": draft.status(section, row)}
        for row in found[offset : offset + limit]
    ]
    return RowPage(page, len(found))


def row_label(draft: TableDraft, section: str, row: RowId) -> dict:
    names = _Names(draft, section)
    return {"id": row, "key": names.key_text(row), "name": names.name(row), "status": draft.status(section, row)}


def find_key(draft: TableDraft, value: int) -> tuple[str, RowId] | None:
    """The (section, row) whose key starts with `value`, or None."""
    for section in draft.table.row_sections:
        for row, key in enumerate(draft.client_keys(section.name)):
            if key[0] == value:
                return section.name, str(row)
    return None


def _matching(draft: TableDraft, section: str, names: _Names, rows: Sequence[RowId], query: str) -> list[RowId]:
    folded = query.lower()
    patterns = [folded.encode("utf-16-le"), folded.encode("utf-8")]
    # Reading the first text of a row takes a walk, too slow for a large table.
    name_of = names.name if len(rows) <= _MAX_NAMED_ROWS else names.linked_name
    exact: list[RowId] = []
    others: list[RowId] = []
    for row in rows:
        key = names.key_text(row)
        if key == query:
            exact.append(row)
        elif (
            folded in key
            or folded in name_of(row).lower()
            or (len(folded) > 1 and any(pattern in draft.row(section, row).lower() for pattern in patterns))
        ):
            others.append(row)
    return exact + others


class _Names:
    """What a row is called: the in-game name of its key, else the first text it holds."""

    def __init__(self, draft: TableDraft, section: str) -> None:
        self._draft = draft
        self._section = section
        self._target = self._key_target()
        self._strings = draft.strings

    def key_text(self, row: RowId) -> str:
        key = self._draft.row_key(self._section, row)
        return " / ".join(map(str, key)) if key is not None else f"#{row}"

    def name(self, row: RowId) -> str:
        name = self.linked_name(row)
        if not name:
            name = _first_text(self._draft.format(self._section), self._draft.row(self._section, row), self._strings)
        return name[:_NAME_LENGTH]

    def linked_name(self, row: RowId) -> str:
        if self._target is None:
            return ""
        key = self._draft.row_key(self._section, row)
        return self._target.name(key[0]) if key is not None and key[0] > 0 else ""

    def _key_target(self) -> LinkTarget | None:
        key = self._draft.key(self._section)
        if key is None:
            return None
        name = self._draft.table.name
        if self._draft.table.row_sections[0].name == self._section and (own := target_of(name)) is not None:
            return own
        links = (link_of(name, path[-1]) for path in key.parts[0])
        return next((link for link in links if link is not None), None)


def _first_text(fmt: RowFormat, data: bytes, strings: Sequence[str]) -> str:
    for _path, node in leaves(fmt.read(data)):
        if is_string(node):
            text = value_text(node, data)
        elif node.is_text_ref and (index := int(value_text(node, data))) < len(strings):
            text = strings[index]
        else:
            continue
        if text.strip():
            return " ".join(text.split())
    return ""
