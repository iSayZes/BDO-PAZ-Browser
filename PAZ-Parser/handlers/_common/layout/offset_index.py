"""The offset companion of a table: a list of keys with the offset and size of the row each one names."""
from __future__ import annotations

import struct
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import TYPE_CHECKING

from .model import OFFSET_FIELD, SIZE_FIELD, Structure
from .type_grammar import NUMBER_SIZES

if TYPE_CHECKING:
    from .table_file import Section, TableFile

Span = tuple[int, int]
_U32 = struct.Struct("<I")


@dataclass(frozen=True)
class IndexColumns:
    """The companion's list of rows and what a row holds where."""

    section: Section
    offset_at: int
    size_at: int
    # (position, number type) of every other field: the row's key.
    keys: tuple[tuple[int, str], ...]


@dataclass(frozen=True)
class IndexEntry:
    row: int
    offset: int
    size: int


@dataclass(frozen=True)
class IndexRule:
    """How the companion points at the rows of `section`: `offset = row start + lead`, `size = row size - lead`."""

    section: str
    lead: int
    # Row of the companion -> row of the table.
    targets: tuple[int, ...]
    columns: IndexColumns


def index_columns(index: TableFile) -> IndexColumns | None:
    """The columns of the companion, or None when it holds no plain list of offsets."""
    for section in index.row_sections:
        at = 0
        keys: list[tuple[int, str]] = []
        offsets: list[int] = []
        sizes: list[int] = []
        for field in index.structures[section.type_name].fields:
            if field.type_text not in NUMBER_SIZES:
                break
            if OFFSET_FIELD.match(field.name):
                offsets.append(at)
            elif SIZE_FIELD.match(field.name):
                sizes.append(at)
            else:
                keys.append((at, field.type_text))
            at += NUMBER_SIZES[field.type_text]
        else:
            if len(offsets) == len(sizes) == 1:
                return IndexColumns(section, offsets[0], sizes[0], tuple(keys))
    return None


def read_entries(index: TableFile) -> list[IndexEntry] | None:
    """The companion's entries by offset, or None when it holds no plain list of offsets."""
    columns = index_columns(index)
    if columns is None:
        return None
    entries = [
        IndexEntry(
            row, _U32.unpack_from(index.data, start + columns.offset_at)[0], _U32.unpack_from(index.data, start + columns.size_at)[0]
        )
        for row, (start, _end) in enumerate(columns.section.spans)
    ]
    return sorted(entries, key=lambda entry: entry.offset)


def external_sizes(structures: Mapping[str, Structure], entries: Sequence[IndexEntry] | None) -> dict[str, dict[int, int]]:
    """What a walk needs for the structures the companion sizes: its file name -> offset -> size."""
    if entries is None:
        return {}
    sizes = {entry.offset: entry.size for entry in entries}
    return {s.size.external: sizes for s in structures.values() if s.size is not None and s.size.external}


def tiled_spans(entries: Sequence[IndexEntry], pos: int) -> list[Span] | None:
    """The rows from `pos` on, when the entries cover them back to back with one lead."""
    if not entries or entries[0].offset < pos:
        return None
    lead = entries[0].offset - pos
    spans: list[Span] = []
    at = pos
    for entry in entries:
        if entry.offset != at + lead:
            return None
        spans.append((at, entry.offset + entry.size))
        at = entry.offset + entry.size
    return spans


def index_rule(sections: Sequence[Section], index: TableFile, entries: Sequence[IndexEntry]) -> IndexRule | None:
    """The rule by which the companion places the rows of one of `sections`, or None when it places something else."""
    columns = index_columns(index)
    if columns is None:
        return None
    for section in sections:
        if not section.is_rows or not section.is_repeated:
            continue
        if not entries and not section.spans:
            return IndexRule(section.name, 0, (), columns)
        spans = tiled_spans(entries, section.start)
        if spans is None or tuple(spans) != section.spans:
            continue
        targets = [0] * len(entries)
        for row, entry in enumerate(entries):
            targets[entry.row] = row
        return IndexRule(section.name, entries[0].offset - section.start, tuple(targets), columns)
    return None
