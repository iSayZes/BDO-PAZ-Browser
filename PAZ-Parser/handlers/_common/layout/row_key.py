"""Which fields of a row hold its key, worked out from the rows and the offset companion."""
from __future__ import annotations

import re
import struct
from collections.abc import Sequence
from dataclasses import dataclass

from .model import Structure
from .row_edit import RowFormat, find_node, set_value, value_text
from .table_file import TableFile
from .tree import Node, leaves, read_leaf
from .type_grammar import NUMBER_SIZES
from .values import FLOATS, NUMBER_FORMATS, number_text

# Rows compared to find the fields that repeat the key.
_SAMPLE_ROWS = 24
# With fewer different keys, a field equal to the key in every row may be chance.
_MIN_KEYS = 3

FieldPath = tuple[str, ...]
Key = tuple[int, ...]
_KEY_NAME = re.compile(r"(^|_)(key|id|no|index)$")
_FIXED_OFFSET = re.compile(r"^\+0x([0-9A-Fa-f]+)$")


@dataclass(frozen=True)
class RowKey:
    """Per part of the key, every field that holds it, the first one first."""

    parts: tuple[tuple[FieldPath, ...], ...]

    def values(self, fmt: RowFormat, row: bytes) -> Key:
        return tuple(_number_at(fmt, row, paths[0]) for paths in self.parts)

    def with_values(self, fmt: RowFormat, row: bytes, values: Sequence[int]) -> bytes:
        """`row` with another key in every field that holds it."""
        for paths, value in zip(self.parts, values):
            for path in paths:
                row = set_value(fmt, row, path, str(value))
        return row


def find_row_key(table: TableFile, section_name: str) -> RowKey | None:
    """The key of a section's rows: what the companion lists them by, else a number no two rows share.

    None when the rows hold no such field, so a new row could not be told apart.
    """
    section = table.section(section_name)
    if not section.is_repeated or not section.spans:
        return None
    count = len(section.spans)
    rows = sorted({*range(0, count, max(1, count // _SAMPLE_ROWS)), count - 1})
    fmt = table.row_format(section_name)
    samples = [_numbers(fmt.read(data), data) for data in (table.row_bytes(section_name, row) for row in rows)]
    if table.rule is not None and table.rule.section == section_name:
        wanted = _companion_keys(table, rows)
    else:
        path = _key_path(samples)
        if path is None:
            return None
        wanted = [[sample[path] for sample in samples]]
    parts = [_holders(samples, values) for values in wanted]
    return RowKey(tuple(parts)) if parts and all(parts) else None


def _number_at(fmt: RowFormat, row: bytes, path: FieldPath) -> int:
    if not any(part.isdigit() for part in path):
        leaf = read_leaf(row, fmt.structure, fmt.structures, fmt.plans, path)
        if leaf is not None:
            start, end, type_name = leaf
            return int(number_text(type_name, row[start:end]))
    return int(value_text(find_node(fmt.read(row), path), row))


def _key_path(samples: Sequence[dict[FieldPath, int]]) -> FieldPath | None:
    """The first number of the rows when no two rows share it, else the first such field with a key's name."""
    for at, path in enumerate(samples[0]):
        if at and not _KEY_NAME.search(path[-1]):
            continue
        values = {sample[path] for sample in samples if path in sample}
        if len(values) == len(samples):
            return path
    return None


def read_keys(table: TableFile, section_name: str, key: RowKey) -> list[Key]:
    """The key of every row, without walking the rows when it sits at a fixed place in them."""
    section = table.section(section_name)
    fmt = table.row_format(section_name)
    places = [_fixed_place(fmt, paths[0]) for paths in key.parts]
    known = [place for place in places if place is not None]
    if len(known) < len(places):
        return [key.values(fmt, table.data[start:end]) for start, end in section.spans]
    return [tuple(read.unpack_from(table.data, start + at)[0] for at, read in known) for start, _end in section.spans]


def _fixed_place(fmt: RowFormat, path: FieldPath) -> tuple[int, struct.Struct] | None:
    """Offset in the row and reader of a number whose place no other field moves, else None."""
    structure: Structure | None = fmt.structure
    at = 0
    for name in path:
        field = next((field for field in structure.fields if field.name == name), None) if structure is not None else None
        place = _FIXED_OFFSET.match(field.offset) if field is not None else None
        if field is None or place is None:
            return None
        at += int(place.group(1), 16)
        if field.type_text in NUMBER_SIZES:
            return at, struct.Struct(f"<{NUMBER_FORMATS[field.type_text]}")
        structure = fmt.structures.get(field.type_text)
    return None


def _companion_keys(table: TableFile, rows: Sequence[int]) -> list[list[int]]:
    """Per key column of the companion, its values for `rows` of the table."""
    assert table.rule is not None and table.index is not None
    columns = table.rule.columns
    index_rows = {target: row for row, target in enumerate(table.rule.targets)}
    keys: list[list[int]] = []
    for at, type_name in columns.keys:
        values = []
        for row in rows:
            raw = table.index.row_bytes(columns.section.name, index_rows[row])
            values.append(int(number_text(type_name, raw[at : at + NUMBER_SIZES[type_name]])))
        keys.append(values)
    return keys


def _holders(samples: Sequence[dict[FieldPath, int]], values: Sequence[int]) -> tuple[FieldPath, ...]:
    paths = tuple(path for path in samples[0] if all(sample.get(path) == value for sample, value in zip(samples, values)))
    return paths if len(set(values)) >= _MIN_KEYS else paths[:1]


def _numbers(row: Node, data: bytes) -> dict[FieldPath, int]:
    return {
        path: int(value_text(node, data))
        for path, node in leaves(row)
        if node.type_name in NUMBER_SIZES and node.type_name not in FLOATS and not node.is_derived
    }
