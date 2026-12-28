"""Which columns the open table shows, and the records behind its page.

The app installs both around a page render: the user's column choices
(`table_view()`, from `api/bdo_api_preview.py`) and the page's records
(`page_records()`, from `PreviewHandler`). `html.table()` reads them, so a
handler passes nothing. Without a view (`browser.py`, tests) a table shows
the handler's own columns.
"""

from __future__ import annotations

import threading
from collections.abc import Iterator, Mapping, Sequence
from contextlib import contextmanager
from dataclasses import dataclass, field

_UNKNOWN_FIELD_PREFIXES = ("unknown_", "padding_")
# Where the parser found a record, not values of the game table.
_PARSER_FIELDS = frozenset({
    "row", "offset", "size", "data_offset", "data_size", "payload_offset", "payload_size",
    "record_offset", "record_size", "record_start",
})


@dataclass(frozen=True)
class TableView:
    """The user's column choices for one file: column key -> shown, and -> pinned.

    A column without a choice follows its default: the handler's columns
    show, the other record fields do not, and the first column is pinned.
    `show_unknown` offers the `unknown_*` and `padding_*` fields too, and
    shows them by default.
    """

    choices: Mapping[str, bool] = field(default_factory=dict)
    show_unknown: bool = False
    pins: Mapping[str, bool] = field(default_factory=dict)

    def shows(self, key: str, default: bool) -> bool:
        return self.choices.get(key, default)

    def is_pinned(self, key: str, default: bool) -> bool:
        return self.pins.get(key, default)

    def offers(self, name: str) -> bool:
        """True when record field `name` can be a column of its own."""
        return name not in _PARSER_FIELDS and (self.show_unknown or is_known_field(name))


def is_known_field(name: str) -> bool:
    """False for `unknown_*` and `padding_*` record fields."""
    return not name.startswith(_UNKNOWN_FIELD_PREFIXES)


class _State(threading.local):
    """Per thread, since the UI's calls run on several."""

    view: TableView | None = None
    records: Sequence[dict] = ()
    is_sortable: bool = True


_state = _State()


@contextmanager
def table_view(view: TableView) -> Iterator[None]:
    """Render tables with `view` inside the block."""
    previous = _state.view
    _state.view = view
    try:
        yield
    finally:
        _state.view = previous


@contextmanager
def page_records(records: Sequence[dict], is_sortable: bool = True) -> Iterator[None]:
    """Offer the fields of `records`, one per table row, as columns inside the block.

    `is_sortable` is False for a handler that sorts from its own index and so
    cannot sort by a field it does not declare.
    """
    previous = (_state.records, _state.is_sortable)
    _state.records, _state.is_sortable = records, is_sortable
    try:
        yield
    finally:
        _state.records, _state.is_sortable = previous


def current_view() -> TableView | None:
    return _state.view


def current_records() -> Sequence[dict]:
    return _state.records


def are_records_sortable() -> bool:
    return _state.is_sortable
