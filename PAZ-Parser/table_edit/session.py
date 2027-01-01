"""The open drafts of a loaded client: its tables, and the texts of its LOC file."""
from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass

from _common.layout.rebuilt_index import build_companion, table_of_companion
from _common.layout.store import layouts_of
from _common.layout.table_file import TableFile, index_file_of, open_table
from _common.layout.values import ValueProblem

from paz import native_backend
from paz.table_rename import are_tables_renamed, known_name
from paz.writer.loc_file import LocKey
from paz.writer.text_edits import SavedText

from .draft import TableDraft
from .text_draft import TextDraft

TABLE_SUFFIXES = (".bss", ".dbss")
# Clean drafts kept open; one with unsaved changes always is.
_MAX_CLEAN_DRAFTS = 4


@dataclass(frozen=True)
class ClientFiles:
    """How the session reads the loaded client."""

    version: int | None
    # Internal path -> the file as the client holds it, or None.
    read: Callable[[str], bytes | None]
    # The same from before any edit; None for a file no write has touched.
    read_original: Callable[[str], bytes | None]
    # The path a file is stored at: old clients have some tables only as `#na#<name>`,
    # client 3569 and later have `x.dbss` as `x.bss`.
    real_path: Callable[[str], str] = str
    # The texts of a LOC file that earlier writes changed.
    saved_texts: Callable[[str], Mapping[LocKey, SavedText]] = lambda _name: {}


class EditSession:
    """Drafts by the internal path of their table. Not thread-safe, the caller holds a lock."""

    def __init__(self, files: ClientFiles) -> None:
        self._files = files
        self._drafts: dict[str, TableDraft] = {}
        self._texts: dict[str, TextDraft] = {}

    @staticmethod
    def can_edit(path: str) -> bool:
        """True for a table whose format has a layout and is not the offset companion of another one."""
        name = _name(path)
        return name.endswith(TABLE_SUFFIXES) and not _is_companion(name) and layouts_of(name) is not None

    def draft(self, path: str) -> TableDraft:
        """The draft of the table at `path`, opened on first use. Raises ValueProblem when no layout reads it."""
        draft = self._drafts.pop(path, None)
        if draft is None:
            draft = self._open(path)
        # Last in the dict is the one used last.
        self._drafts[path] = draft
        clean = [other for other, opened in self._drafts.items() if not opened.change_count]
        for other in clean[:-_MAX_CLEAN_DRAFTS]:
            del self._drafts[other]
        return draft

    def unsaved(self) -> dict[str, TableDraft]:
        return {path: draft for path, draft in sorted(self._drafts.items()) if draft.change_count}

    def text_draft(self, name: str) -> TextDraft:
        """The draft of the LOC file `name`."""
        return self._texts.setdefault(name, TextDraft(self._files.saved_texts(name)))

    def unsaved_texts(self) -> dict[str, TextDraft]:
        return {name: draft for name, draft in sorted(self._texts.items()) if draft.change_count}

    def discard(self, path: str | None = None) -> None:
        """Drop the changes to one table or LOC file, or to all."""
        if path is None:
            self._drafts.clear()
            self._texts.clear()
        else:
            self._drafts.pop(path, None)
            self._texts.pop(path, None)

    def files_to_write(self) -> dict[str, bytes]:
        """Internal path -> new content of every file the drafts change, read back before it is returned."""
        written: dict[str, bytes] = {}
        for path, draft in self.unsaved().items():
            files = {f"{_folder(path)}{name}": data for name, data in draft.write().items()}
            if files:
                self._check(path, draft, files)
            # A renamed client ships no offset companions, so none is added to it.
            written.update((self._files.real_path(file), data) for file, data in files.items() if self._files.read(file) is not None)
        return written

    def _open(self, path: str) -> TableDraft:
        if not self.can_edit(path):
            raise ValueProblem("noLayout", name=_name(path))
        table = self.open_table(path)
        original_data = self._files.read_original(path)
        if original_data is None or original_data == table.data:
            return TableDraft(table)
        return TableDraft(table, self._table(path, lambda other: original_data if other == path else self._files.read_original(other)))

    def open_table(self, path: str) -> TableFile:
        """The table at `path` as the client holds it, without a draft."""
        return self._table(path, self._files.read)

    def _table(self, path: str, read: Callable[[str], bytes | None]) -> TableFile:
        name = _known(path)
        compiled = layouts_of(name)
        if compiled is None:
            raise ValueProblem("noLayout", name=name)

        def read_file(file: str) -> bytes | None:
            data = read(f"{_folder(path)}{file}")
            if data is not None or not are_tables_renamed() or table_of_companion(file) != name.lower():
                return data
            table = read(f"{_folder(path)}{name}")
            return None if table is None else build_companion(name.lower(), table, self._files.version, native_backend.LAYOUT_PLACES)

        return open_table(name, compiled, self._files.version, read_file)

    def _check(self, path: str, draft: TableDraft, files: dict[str, bytes]) -> None:
        """Read the new files back. Raises ValueProblem when the changed rows are not in them."""
        table = self._table(path, lambda other: files.get(other) or self._files.read(other))
        for section in table.row_sections:
            wanted = [data for _row, _old, data in draft.unsaved(section.name) if data is not None]
            if wanted and not set(wanted) <= {table.data[start:end] for start, end in section.spans}:
                raise ValueProblem("notWritten", name=table.name)


def _is_companion(name: str) -> bool:
    """True for the offset file of another table, whose rows the writer works out."""
    stem, _, suffix = name.rpartition(".")
    if not stem.endswith("offset"):
        return False
    table = f"{stem.removesuffix('offset')}.{suffix}"
    layouts = layouts_of(table)
    return layouts is not None and any(index_file_of(table, layouts, order) == name for order in range(len(layouts.layouts)))


def related_files(path: str) -> tuple[str, ...]:
    """A table and its offset companion, whichever of the two `path` names: they are only right together."""
    stem, dot, suffix = path.rpartition(".")
    table = f"{stem.removesuffix('offset')}{dot}{suffix}"
    return table, f"{table.rpartition('.')[0]}offset{dot}{suffix}"


def _name(path: str) -> str:
    return _known(path).lower()


def _known(path: str) -> str:
    """The file name the format docs know the table at `path` by."""
    return known_name(path.rsplit("/", 1)[-1], lambda name: layouts_of(name) is not None)


def _folder(path: str) -> str:
    return path[: path.rfind("/") + 1]
