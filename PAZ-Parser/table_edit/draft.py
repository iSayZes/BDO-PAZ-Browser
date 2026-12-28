"""One table with unsaved edits: the client's rows, the original ones, and the changes on top."""
from __future__ import annotations

from collections.abc import Callable, Iterator, Sequence
from dataclasses import dataclass, field

from _common.layout.row_edit import (
    RowFormat,
    add_item,
    can_resize,
    find_node,
    remove_item,
    set_bytes,
    set_value,
)
from _common.layout.row_key import Key, RowKey, find_row_key, read_keys
from _common.layout.table_file import TableFile
from _common.layout.table_write import SectionEdit, write_table
from _common.layout.values import ValueProblem

from .row_match import RowMatch

# A row of the client is named by its position, one added in this draft by `+N`,
# and one of the original file that an earlier write removed by `-N`.
RowId = str
Path = tuple[str, ...]
# Rows looked through for an item to copy into an empty list.
_TEMPLATE_ROWS = 2000


@dataclass
class _Added:
    after: int
    data: bytes


@dataclass
class _SectionDraft:
    changed: dict[int, bytes] = field(default_factory=dict)
    removed: set[int] = field(default_factory=set)
    added: dict[RowId, _Added] = field(default_factory=dict)

    @property
    def count(self) -> int:
        return len(self.changed) + len(self.removed) + len(self.added)


class TableDraft:
    """The edits of one table since the last write. Every change checks the row it makes, or raises ValueProblem."""

    def __init__(self, table: TableFile, original: TableFile | None = None) -> None:
        """`original` is the file as the client came with it, when an earlier write changed it."""
        self.table = table
        self.original = original if original is not None else table
        self.new_strings: list[str] = []
        self._drafts: dict[str, _SectionDraft] = {section.name: _SectionDraft() for section in table.row_sections}
        self._matches: dict[str, RowMatch] = {}
        self._keys: dict[str, RowKey | None] = {}
        self._client_keys: dict[str, list[Key]] = {}
        self._next_added = 1

    # ── Reading ──────────────────────────────────────────────────────────────

    @property
    def change_count(self) -> int:
        return sum(draft.count for draft in self._drafts.values())

    @property
    def strings(self) -> tuple[str, ...]:
        return (*self.table.strings, *self.new_strings)

    def format(self, section: str) -> RowFormat:
        return self.table.row_format(section)

    def key(self, section: str) -> RowKey | None:
        if section not in self._keys:
            self._keys[section] = find_row_key(self.table, section)
        return self._keys[section]

    def client_keys(self, section: str) -> list[Key]:
        """The key of every row of the client's file; empty for rows without one."""
        if section not in self._client_keys:
            key = self.key(section)
            self._client_keys[section] = read_keys(self.table, section, key) if key is not None else []
        return self._client_keys[section]

    def row_key(self, section: str, row: RowId) -> Key | None:
        key = self.key(section)
        if key is None:
            return None
        draft = self._drafts[section]
        if row[0] not in "+-" and int(row) not in draft.changed:
            return self.client_keys(section)[int(row)]
        return key.values(self.format(section), self.row(section, row))

    def row_ids(self, section: str) -> Iterator[RowId]:
        """Every row in file order, removed ones included."""
        added: dict[int, list[RowId]] = {}
        for row_id, row in self._drafts[section].added.items():
            added.setdefault(row.after, []).append(row_id)
        gone: dict[int, list[RowId]] = {}
        for row, after in self._match(section).gone:
            gone.setdefault(after, []).append(f"-{row}")
        yield from (*gone.get(-1, []), *added.get(-1, []))
        for row in range(len(self.table.section(section).spans)):
            yield str(row)
            yield from gone.get(row, [])
            yield from added.get(row, [])

    def row(self, section: str, row: RowId) -> bytes:
        """The row's bytes with its edits; raises ValueProblem for a row that is not there."""
        draft = self._drafts.get(section)
        if draft is not None:
            if row in draft.added:
                return draft.added[row].data
            if row.startswith("-") and row[1:].isdigit():
                return self.original.row_bytes(section, int(row[1:]))
            if row.isdigit() and int(row) < len(self.table.section(section).spans):
                return draft.changed.get(int(row), self.table.row_bytes(section, int(row)))
        raise ValueProblem("noRow")

    def original_row(self, section: str, row: RowId) -> bytes | None:
        """The row as the client came with it; None for an added one."""
        if row.startswith("+"):
            return None
        if row.startswith("-"):
            return self.original.row_bytes(section, int(row[1:]))
        return self._match(section).original_row(int(row))

    def status(self, section: str, row: RowId) -> str:
        """`added`, `removed`, `changed` or ``, compared with the original file."""
        if row.startswith("-") or (row.isdigit() and int(row) in self._drafts[section].removed):
            return "removed"
        original = self.original_row(section, row)
        if original is None:
            return "added"
        if self.original is self.table and int(row) not in self._drafts[section].changed:
            return ""
        return "changed" if self.row(section, row) != original else ""

    def unsaved(self, section: str) -> Iterator[tuple[RowId, bytes | None, bytes | None]]:
        """(row, bytes in the client, bytes of the draft) of every unsaved change; None where the row is missing."""
        draft = self._drafts[section]
        for row in sorted(draft.changed.keys() | draft.removed):
            yield str(row), self.table.row_bytes(section, row), None if row in draft.removed else draft.changed[row]
        for row_id, added in draft.added.items():
            yield row_id, None, added.data

    # ── Editing ──────────────────────────────────────────────────────────────

    def set_value(self, section: str, row: RowId, path: Path, text: str) -> None:
        self._edit(section, row, lambda data: set_value(self.format(section), data, path, text))

    def set_values(self, section: str, row: RowId, values: Sequence[tuple[Path, str]]) -> None:
        """Set several fields as one change, so the parts of a key are checked together."""
        def changed(data: bytes) -> bytes:
            for path, text in values:
                data = set_value(self.format(section), data, path, text)
            return data

        self._edit(section, row, changed)

    def set_text(self, section: str, row: RowId, path: Path, text: str) -> None:
        """Point a string table index at `text`, which is added to the table when it is new.

        Other rows may use the old text, so it is never changed in place.
        """
        self.set_value(section, row, path, str(self._string_index(text)))

    def add_item(self, section: str, row: RowId, path: Path) -> None:
        def grown(data: bytes) -> bytes:
            fmt = self.format(section)
            node = find_node(fmt.read(data), path)
            return add_item(fmt, data, path, None if node.children else self._item_template(section, path))

        self._edit(section, row, grown)

    def remove_item(self, section: str, row: RowId, path: Path, index: int) -> None:
        self._edit(section, row, lambda data: remove_item(self.format(section), data, path, index))

    def restore_field(self, section: str, row: RowId, path: Path) -> None:
        """Give the field at `path` its original value, with the count next to a list."""
        original = self.original_row(section, row)
        if original is None:
            raise ValueProblem("noOriginal")
        self._check_strings()
        node = find_node(self.original.row_format(section).read(original), path)
        self._edit(section, row, lambda data: set_bytes(self.format(section), data, path, original[node.start : node.end]))

    def restore_row(self, section: str, row: RowId) -> RowId | None:
        """Give the row its original bytes, bring back a removed one, or drop an added one; the row's ID after it."""
        draft = self._drafts[section]
        if row in draft.added:
            del draft.added[row]
            return None
        self._check_strings()
        if row.startswith("-"):
            after = next(after for gone, after in self._match(section).gone if gone == int(row[1:]))
            return self._add(section, after, self.original.row_bytes(section, int(row[1:])))
        self.row(section, row)
        draft.removed.discard(int(row))
        original = self.original_row(section, row)
        if original is None:
            # Added by an earlier write, so the original file does not have it.
            draft.removed.add(int(row))
        else:
            self._put(section, row, original)
        return row

    def undo_row(self, section: str, row: RowId) -> None:
        """Drop the unsaved changes of a row."""
        draft = self._drafts[section]
        if row in draft.added:
            del draft.added[row]
        elif row.isdigit():
            draft.changed.pop(int(row), None)
            draft.removed.discard(int(row))

    def remove_row(self, section: str, row: RowId) -> None:
        self._check_rows_can_move(section)
        draft = self._drafts[section]
        if row in draft.added:
            del draft.added[row]
            return
        self.row(section, row)
        if row.isdigit():
            draft.changed.pop(int(row), None)
            draft.removed.add(int(row))

    def duplicate_row(self, section: str, row: RowId) -> RowId:
        """A copy of the row behind it, with the next free key."""
        self._check_rows_can_move(section)
        data = self.row(section, row)
        key = self.key(section)
        if key is not None:
            taken = self._taken_keys(section)
            values = key.values(self.format(section), data)
            while values in taken:
                values = (*values[:-1], values[-1] + 1)
            data = key.with_values(self.format(section), data, values)
        elif self.table.rule is not None and self.table.rule.section == section:
            raise ValueProblem("noKey")
        after = self._drafts[section].added[row].after if row in self._drafts[section].added else int(row)
        return self._add(section, after, data)

    # ── Writing ──────────────────────────────────────────────────────────────

    def write(self) -> dict[str, bytes]:
        """The files that change, by name: the table, and its companion when that has to follow."""
        edits = {section: self._section_edit(section) for section in self._drafts}
        if all(edit.is_empty for edit in edits.values()):
            return {}
        return write_table(self.table, edits, self.new_strings)

    def _section_edit(self, section: str) -> SectionEdit:
        """The section's changes; in a table sorted by key, new and renamed rows go to their key's place."""
        draft = self._drafts[section]
        added = [(row.after, row.data) for row in draft.added.values()]
        keys = self.client_keys(section) if draft.changed or added else []
        key = self.key(section)
        is_sorted = len(keys) > 1 and all(low < high for low, high in zip(keys, keys[1:]))
        if key is None or not is_sorted:
            return SectionEdit(dict(draft.changed), frozenset(draft.removed), added)
        fmt = self.format(section)
        renamed = {row: data for row, data in draft.changed.items() if key.values(fmt, data) != keys[row]}
        moved = sorted((key.values(fmt, data), data) for data in (*renamed.values(), *(data for _after, data in added)))
        return SectionEdit(
            {row: data for row, data in draft.changed.items() if row not in renamed},
            frozenset(draft.removed | renamed.keys()),
            [(sum(1 for other in keys if other < values) - 1, data) for values, data in moved],
        )

    # ── Helpers ──────────────────────────────────────────────────────────────

    def _match(self, section: str) -> RowMatch:
        if section not in self._matches:
            self._matches[section] = RowMatch.of(self.table, self.original, section, self.key(section))
        return self._matches[section]

    def _edit(self, section: str, row: RowId, change: Callable[[bytes], bytes]) -> None:
        if row.startswith("-") or (row.isdigit() and int(row) in self._drafts[section].removed):
            raise ValueProblem("rowRemoved")
        old = self.row(section, row)
        new = change(old)
        if len(new) != len(old) and not self.table.can_resize:
            raise ValueProblem("fixedSize", name=self.table.name)
        self._check_key(section, row, old, new)
        self._put(section, row, new)

    def _put(self, section: str, row: RowId, data: bytes) -> None:
        draft = self._drafts[section]
        if row in draft.added:
            draft.added[row].data = data
        elif data == self.table.row_bytes(section, int(row)):
            draft.changed.pop(int(row), None)
        else:
            draft.changed[int(row)] = data

    def _check_key(self, section: str, row: RowId, old: bytes, new: bytes) -> None:
        """Refuse a key another row has, in a table where keys tell the rows apart."""
        key = self.key(section)
        if key is None:
            return
        values = key.values(self.format(section), new)
        if values == key.values(self.format(section), old):
            return
        keys = self.client_keys(section)
        if len(set(keys)) == len(keys) and values in self._taken_keys(section, but=row):
            raise ValueProblem("keyTaken", value=" / ".join(map(str, values)))

    def _taken_keys(self, section: str, but: RowId | None = None) -> set[Key]:
        key = self.key(section)
        assert key is not None
        draft = self._drafts[section]
        fmt = self.format(section)
        keys = {values for at, values in enumerate(self.client_keys(section)) if at not in draft.changed and at not in draft.removed and str(at) != but}
        keys.update(key.values(fmt, data) for at, data in draft.changed.items() if str(at) != but)
        keys.update(key.values(fmt, added.data) for row, added in draft.added.items() if row != but)
        return keys

    def _add(self, section: str, after: int, data: bytes) -> RowId:
        row = f"+{self._next_added}"
        self._next_added += 1
        self._drafts[section].added[row] = _Added(after, data)
        return row

    def _check_rows_can_move(self, section: str) -> None:
        if not self.table.can_resize:
            raise ValueProblem("fixedSize", name=self.table.name)
        if not self.table.section(section).can_add_rows:
            raise ValueProblem("fixedRows")

    def _check_strings(self) -> None:
        """Original bytes hold indexes into the original string table, which writes only add to."""
        strings = self.original.strings
        if self.table.strings[: len(strings)] != strings:
            raise ValueProblem("otherStrings")

    def _string_index(self, text: str) -> int:
        strings = self.strings
        if text in strings:
            return strings.index(text)
        if not self.table.can_resize or not self.table.has_string_table:
            raise ValueProblem("fixedSize", name=self.table.name)
        self.new_strings.append(text)
        return len(strings)

    def _item_template(self, section: str, path: Path) -> bytes | None:
        """An item of the same list in another row, for a row whose list is empty."""
        fmt = self.format(section)
        for start, end in self.table.section(section).spans[:_TEMPLATE_ROWS]:
            data = self.table.data[start:end]
            row = fmt.read(data)
            try:
                node = find_node(row, path)
            except ValueProblem:
                continue
            if node.children and can_resize(find_node(row, path[:-1]), node):
                return data[node.children[0].start : node.children[0].end]
        return None
