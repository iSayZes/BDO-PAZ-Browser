"""A table file written back with changed rows.

The rows are joined again and what depends on them is worked out: row counts,
the ends stored at the top level (`table_start`), the string table and the
offset companion. Everything else is copied.
"""
from __future__ import annotations

import struct
from collections.abc import Mapping, Sequence, Set
from dataclasses import dataclass, field

from .offset_index import IndexRule
from .row_key import RowKey, find_row_key
from .table_file import BOUNDARY_FIELD, STRING_TABLE, Section, TableFile
from .type_grammar import NUMBER_SIZES
from .values import NUMBER_FORMATS, ValueProblem, encode_number, encode_string, number_text


@dataclass(frozen=True)
class SectionEdit:
    """New bytes per row, rows left out, and rows added behind an existing one (-1 for the front)."""

    changed: Mapping[int, bytes] = field(default_factory=dict)
    removed: frozenset[int] = frozenset()
    added: Sequence[tuple[int, bytes]] = ()

    @property
    def is_empty(self) -> bool:
        return not (self.changed or self.removed or self.added)


def write_table(table: TableFile, edits: Mapping[str, SectionEdit], new_strings: Sequence[str] = ()) -> dict[str, bytes]:
    """The table with its rows edited, and its companion when that changes too: file name -> bytes.

    Raises ValueProblem when an edit changes a row's size and the table cannot be laid out again.
    """
    edits = {name: edit for name, edit in edits.items() if not edit.is_empty}
    if not edits and not new_strings:
        return {}
    if not table.can_resize and (new_strings or any(_resizes(table.section(name), edit) for name, edit in edits.items())):
        raise ValueProblem("fixedSize", name=table.name)
    if any((edit.removed or edit.added) and not table.section(name).can_add_rows for name, edit in edits.items()):
        raise ValueProblem("fixedRows")
    written = {table.name: _write(table, edits, new_strings)}
    if written[table.name] == table.data:
        written = {}
    if table.index is not None and table.rule is not None and table.rule.section in edits:
        index_edit = _index_edit(table, table.index, table.rule, edits[table.rule.section])
        if not index_edit.is_empty:
            written[table.index.name] = _write(table.index, {table.rule.columns.section.name: index_edit}, ())
    return written


def _resizes(section: Section, edit: SectionEdit) -> bool:
    return bool(edit.removed or edit.added) or any(
        len(data) != section.spans[row][1] - section.spans[row][0] for row, data in edit.changed.items()
    )


def _new_rows(section: Section, edit: SectionEdit) -> list[tuple[int | None, bytes | None]]:
    """The rows after the edit in order: (old position, new bytes); None bytes for an unchanged row."""
    added: dict[int, list[bytes]] = {}
    for after, data in edit.added:
        added.setdefault(after, []).append(data)
    rows: list[tuple[int | None, bytes | None]] = [(None, data) for data in added.get(-1, [])]
    for row in range(len(section.spans)):
        if row not in edit.removed:
            rows.append((row, edit.changed.get(row)))
        rows.extend((None, data) for data in added.get(row, []))
    return rows


def _write(table: TableFile, edits: Mapping[str, SectionEdit], new_strings: Sequence[str]) -> bytes:
    parts: list[bytes] = []
    starts: dict[int, int] = {}
    counts: dict[str, int] = {}
    places: dict[str, int] = {}
    pos = 0
    for section in table.sections:
        # Of the sections that start at one offset, the last is the one that is not empty.
        starts[section.start] = pos
        places[section.name] = pos
        edit = edits.get(section.name)
        if edit is not None:
            rows = _new_rows(section, edit)
            data = b"".join(table.row_bytes(section.name, row) if new is None and row is not None else new or b"" for row, new in rows)
            if section.count_field is not None:
                counts[section.count_field] = len(rows)
        else:
            data = table.data[section.start : section.end]
            if section.type_name == STRING_TABLE and new_strings:
                data = _with_strings(table, data, new_strings)
        parts.append(data)
        pos += len(data)
    out = bytearray(b"".join(parts))
    for section in table.sections:
        if section.type_name not in ("u32", "u64", "u16") or section.is_repeated:
            continue
        fmt = f"<{NUMBER_FORMATS[section.type_name]}"
        value = struct.unpack_from(fmt, table.data, section.start)[0]
        if section.name in counts:
            struct.pack_into(fmt, out, places[section.name], counts[section.name])
        elif BOUNDARY_FIELD.search(section.name) and value in starts:
            struct.pack_into(fmt, out, places[section.name], starts[value])
    return bytes(out)


def _with_strings(table: TableFile, data: bytes, new_strings: Sequence[str]) -> bytes:
    count = struct.unpack_from("<I", data)[0]
    return struct.pack("<I", count + len(new_strings)) + data[4:] + b"".join(encode_string("pstr", text) for text in new_strings)


def _index_edit(table: TableFile, index: TableFile, rule: IndexRule, edit: SectionEdit) -> SectionEdit:
    """The companion's rows after `edit`: new offsets and sizes, dropped rows, and rows for added ones."""
    section = table.section(rule.section)
    places: dict[int, tuple[int, int]] = {}
    added: list[tuple[bytes, int, int]] = []
    pos = section.start
    for row, new in _new_rows(section, edit):
        if row is not None:
            size = len(new) if new is not None else section.spans[row][1] - section.spans[row][0]
            places[row] = (pos + rule.lead, size - rule.lead)
        else:
            assert new is not None
            size = len(new)
            added.append((new, pos + rule.lead, size - rule.lead))
        pos += size

    key = find_row_key(table, rule.section) if edit.changed or added else None
    changed: dict[int, bytes] = {}
    removed = {row for row, target in enumerate(rule.targets) if target not in places}
    for index_row, target in enumerate(rule.targets):
        if target not in places:
            continue
        old = index.row_bytes(rule.columns.section.name, index_row)
        new = _placed(old, rule, *places[target])
        if key is not None and target in edit.changed:
            values = _key_values(table, rule, key, edit.changed[target])
            if values != _index_key(rule, old):
                # The companion may be sorted by key, so the row goes in again at its new place.
                removed.add(index_row)
                added.append((edit.changed[target], *places[target]))
                continue
        if new != old:
            changed[index_row] = new
    return SectionEdit(changed, frozenset(removed), _added_index_rows(table, index, rule, key, added, removed))


def _added_index_rows(
    table: TableFile, index: TableFile, rule: IndexRule, key: RowKey | None, added: Sequence[tuple[bytes, int, int]], removed: Set[int]
) -> list[tuple[int, bytes]]:
    """Where the companion's new rows go: in key order when it is sorted, else at the end."""
    if not added:
        return []
    if key is None:
        raise ValueProblem("noKey")
    columns = rule.columns
    raw = [index.row_bytes(columns.section.name, row) for row in range(len(columns.section.spans))]
    keys = [_index_key(rule, row) for row in raw]
    is_sorted = all(low < high for low, high in zip(keys, keys[1:]))
    taken = {value for row, value in enumerate(keys) if row not in removed}
    rows: list[tuple[int, tuple[int, ...], bytes]] = []
    for data, offset, size in added:
        values = _key_values(table, rule, key, data)
        if values in taken:
            raise ValueProblem("keyTaken", value=" / ".join(map(str, values)))
        taken.add(values)
        after = sum(1 for other in keys if other < values) - 1 if is_sorted else len(keys) - 1
        rows.append((after, values, _keyed(_placed(raw[0], rule, offset, size), rule, values)))
    return [(after, data) for after, _values, data in sorted(rows)]


def _key_values(table: TableFile, rule: IndexRule, key: RowKey, row: bytes) -> tuple[int, ...]:
    return key.values(table.row_format(rule.section), row)


def _index_key(rule: IndexRule, row: bytes) -> tuple[int, ...]:
    return tuple(int(number_text(name, row[at : at + NUMBER_SIZES[name]])) for at, name in rule.columns.keys)


def _placed(row: bytes, rule: IndexRule, offset: int, size: int) -> bytes:
    out = bytearray(row)
    struct.pack_into("<I", out, rule.columns.offset_at, offset)
    struct.pack_into("<I", out, rule.columns.size_at, size)
    return bytes(out)


def _keyed(row: bytes, rule: IndexRule, values: Sequence[int]) -> bytes:
    for (at, type_name), value in zip(rule.columns.keys, values):
        row = row[:at] + encode_number(type_name, str(value)) + row[at + NUMBER_SIZES[type_name] :]
    return row
