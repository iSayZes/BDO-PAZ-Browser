"""Reads client 3569 and later as the clients before: `x.dbss` tables named `x.bss`, without offset companions.

The names are in `paz/table_rename.py`. A companion the client no longer ships
is built from its table (`_common/layout/rebuilt_index.py`) whenever a handler
or a lookup index asks for it.
"""

from __future__ import annotations

import logging

from _common.layout.rebuilt_index import build_companion, table_of_companion
from bdo_models import PazEntry
from bdo_preview import set_handler_client
from paz import native_backend
from paz.bdo_payload_cache import cached_read_entry_payload
from paz.bdo_paz_extract import trim_payload_padding
from paz.table_rename import are_tables_renamed, has_renamed_tables, set_tables_renamed, table_client

from .bdo_api_helpers import _norm
from .bdo_api_state import ApiState


class RenamedTablesMixin(ApiState):
    def _set_table_client(self, version: int) -> None:
        """Tell handlers which client the folder's tables are read as.

        That is its own .meta version, or the NA/EU client that renamed the
        tables for a renamed client of a region with lower numbers.
        """
        is_renamed = has_renamed_tables(lambda path: self._entry_folded(path) is not None)
        set_tables_renamed(is_renamed)
        self._table_client = table_client(version, is_renamed)
        set_handler_client(self._table_client)
        self._data_digests.set_client(self._table_client)
        with self._rebuilt_lock:
            self._rebuilt_companions.clear()

    def table_file(self, path: str) -> bytes | None:
        """The table or companion at `path`, under the name handlers ask for, without padding; None when there is none."""
        entry = self.get_entry(path)
        if entry is None or self._paz_root is None:
            return self._rebuilt_companion(path)
        return trim_payload_padding(cached_read_entry_payload(self._paz_root / entry.archive_name, entry), entry)

    def client_file_name(self, path: str) -> dict:
        """`{path, name}` of the file a link to `path` opens, as the tree has it.

        Links name a table as its handler does, `title.dbss`, and the page
        shows the name the client gives it, `title.bss`.
        """
        entry = self.get_entry(path)
        stored = _norm(path) if entry is None else _norm(entry.internal_path)
        return {"path": stored, "name": self._shown_path(stored).rpartition("/")[2]}

    def has_table_file(self, path: str) -> bool:
        """Whether the client has the table or companion at `path`, or the table to build the companion from."""
        return self._companion_source(path) is not None

    def _companion_source(self, path: str) -> PazEntry | None:
        """The entry a companion's bytes come from: its own, or its table's when the client dropped it."""
        return self.get_entry(path) or self._dropped_companion_table(path)

    def _has_companion(self, path: str) -> bool:
        return self._entry_ignoring_case(_norm(path)) is not None or self._dropped_companion_table(path) is not None

    def _dropped_companion_table(self, path: str) -> PazEntry | None:
        """The table whose offset companion `path` is, when a renamed client ships the table alone."""
        if not are_tables_renamed():
            return None
        folder, slash, name = _norm(path).rpartition("/")
        table = table_of_companion(name)
        return None if table is None else self.get_entry(f"{folder}{slash}{table}")

    def _rebuilt_companion(self, path: str) -> bytes | None:
        """The offset companion at `path`, built from its table, or None when it is not a dropped one."""
        entry = self._dropped_companion_table(path)
        if entry is None or self._paz_root is None:
            return None
        key = _norm(path).lower()
        # Held while building, so two tables asking for one companion build it once.
        with self._rebuilt_lock:
            companion = self._rebuilt_companions.get(key)
            if companion is None:
                table = table_of_companion(key.rpartition("/")[2])
                assert table is not None
                try:
                    data = self.table_file(entry.internal_path)
                    assert data is not None
                    companion = build_companion(table, data, self._table_client, native_backend.LAYOUT_PLACES)
                except Exception:
                    logging.warning("Could not build %s from %s", path, entry.internal_path, exc_info=True)
                    return None
                self._rebuilt_companions[key] = companion
            return companion
