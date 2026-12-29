"""A whole table file as rows of raw bytes.

Opening finds where every row starts and ends. A fixed-size row or one the
offset companion places is not walked, so `itemenchant.dbss` (200 MB) opens
from its index; single rows are read when they are asked for.
`table_write.py` writes the file back with changed rows.
"""
from __future__ import annotations

import re
import struct
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, replace
from functools import cached_property

from .model import FILE_LAYOUT, OFFSET_FIELD, Structure, companion_key
from .offset_index import IndexEntry, IndexRule, Span, external_sizes, index_rule, read_entries, tiled_spans
from .row_edit import RowFormat
from .store import CompiledLayouts
from .tree import read_row
from .values import ValueProblem, decode_string
from .walk_model import Unwalkable, WalkError
from .walker import StructureRow, Values, Walker

STRING_TABLE = "String Table"
_PABR_MAGIC = b"PABR"
# Top-level fields that hold where the rows or the string table start or end.
BOUNDARY_FIELD = re.compile(r"(?:^|_)(?:start|end|offset)$|^end_of_")
# Rows walked to tell a layout whose rows were placed without a walk from one that only has the same sizes.
_SAMPLE_ROWS = 64
# A file without rows, such as a list of IDs or one set of options, is edited as one row up to this size.
# The world map grids are the larger ones.
_MAX_SINGLE_ROW = 256 * 1024
SINGLE_ROW = "file"


@dataclass(frozen=True)
class Section:
    """One top-level field of a file: a list of rows, one structure, or a plain value."""

    name: str
    type_name: str
    start: int
    end: int
    # The rows of a repeated structure, or the one span of a single one; empty for a plain value.
    spans: tuple[Span, ...]
    count_field: str | None
    is_repeated: bool
    # False when the row count is fixed or tied to something else.
    can_add_rows: bool

    @property
    def is_rows(self) -> bool:
        return bool(self.type_name[0].isupper()) and self.type_name != STRING_TABLE


@dataclass(frozen=True)
class TableFile:
    """An open table by one layout. `rows` are addressed as (section name, position)."""

    name: str
    data: bytes
    structures: Mapping[str, Structure]
    sections: tuple[Section, ...]
    layout: int
    index_name: str | None = None
    index: TableFile | None = None
    rule: IndexRule | None = None
    # The client has an offset companion the layout says nothing about.
    has_unread_index: bool = False

    def section(self, name: str) -> Section:
        return next(section for section in self.sections if section.name == name)

    @property
    def row_sections(self) -> tuple[Section, ...]:
        return tuple(section for section in self.sections if section.is_rows)

    def row_bytes(self, section: str, row: int) -> bytes:
        start, end = self.section(section).spans[row]
        return self.data[start:end]

    def row_format(self, section: str) -> RowFormat:
        return self._formats[section]

    @cached_property
    def _formats(self) -> dict[str, RowFormat]:
        return {section.name: RowFormat(self.structures[section.type_name], self.structures) for section in self.row_sections}

    @cached_property
    def strings(self) -> tuple[str, ...]:
        """The texts of the file's string table, empty without one."""
        table = next((section for section in self.sections if section.type_name == STRING_TABLE), None)
        if table is None:
            return ()
        raw = self.data[table.start : table.end]
        row = read_row(raw, self.structures[STRING_TABLE], self.structures)
        strings = next((node for node in row.children if node.type_name == "pstr"), None)
        return tuple(decode_string("pstr", raw[item.start : item.end]) for item in strings.children) if strings is not None else ()

    @property
    def has_string_table(self) -> bool:
        return any(section.type_name == STRING_TABLE for section in self.sections)

    @property
    def can_resize(self) -> bool:
        """True when rows may change their size: everything that says where a row is can be worked out again."""
        if self.has_unread_index or self.index is not None and (self.rule is None or not self.index.can_resize):
            return False
        return not self._has_unread_trailer and not self._holds_offsets

    @property
    def _has_unread_trailer(self) -> bool:
        if not self.data.startswith(_PABR_MAGIC):
            return False
        end = struct.unpack_from("<I", self.data, len(self.data) - 8)[0]
        return not any(
            section.start == len(self.data) - 8 and BOUNDARY_FIELD.search(section.name) and end in {other.start for other in self.sections}
            for section in self.sections
        )

    @property
    def _holds_offsets(self) -> bool:
        """True when a row of the table itself stores an offset, which only a companion's rows may."""
        if self.name.lower().endswith("offset.dbss"):
            return False
        names = {section.type_name for section in self.row_sections}
        pending = list(names)
        while pending:
            for row_field in self.structures[pending.pop()].fields:
                if OFFSET_FIELD.match(row_field.name):
                    return True
                match = re.match(r"[A-Z][A-Za-z0-9 ]*", row_field.type_text)
                if match and match.group().strip() in self.structures and match.group().strip() not in names:
                    names.add(match.group().strip())
                    pending.append(match.group().strip())
        return False


def index_file_of(name: str, compiled: CompiledLayouts, order: int) -> str | None:
    """The offset companion the layout describes for the table `name`, or None."""
    for structure in compiled.structures(order):
        match = re.match(r"^`(.+)`$", structure)
        if match and match.group(1) != name.lower() and "offset" in match.group(1):
            return match.group(1)
    return None


def open_table(name: str, compiled: CompiledLayouts, client: int | None, read_file: Callable[[str], bytes | None]) -> TableFile:
    """Open `name` by the first layout that fits; `read_file` gives a file of the same folder by name, or None.

    Raises ValueProblem when no layout does.
    """
    data = read_file(name)
    if data is None:
        raise ValueProblem("noField", field=name)
    stem, dot, suffix = name.rpartition(".")
    has_unread_index = index_file_of(name, compiled, 0) is None and read_file(f"{stem}offset{dot}{suffix}") is not None
    problem: Exception | None = None
    for order in compiled.order(client):
        structures = compiled.structures(order)
        number = compiled.layouts[order].number
        index_name = index_file_of(name, compiled, order)
        try:
            index_data = read_file(index_name) if index_name is not None else None
            index = _open(index_name, index_data, structures, number, None) if index_name and index_data is not None else None
            table = replace(_open(name, data, structures, number, index), has_unread_index=has_unread_index)
            _check_sample(table)
            return table
        except (WalkError, Unwalkable, KeyError, struct.error, ValueProblem) as ex:
            problem = problem or ex
    raise ValueProblem("noLayout", name=name) from problem


def _open(name: str, data: bytes, structures: Mapping[str, Structure], layout: int, index: TableFile | None) -> TableFile:
    top_name = companion_key(name.lower()) if companion_key(name.lower()) in structures else FILE_LAYOUT
    top = structures[top_name]
    entries = read_entries(index) if index is not None else None
    walker = _SectionWalker(data, structures, external_sizes(structures, entries), entries)
    walker.walk_top(top)
    sections = tuple(sorted(walker.sections, key=lambda section: (section.start, section.end)))
    if index is None and top_name == FILE_LAYOUT and not any(section.is_rows for section in sections):
        sections = _single_row(data, structures) or sections
    rule = index_rule(sections, index, entries) if index is not None and entries is not None else None
    return TableFile(name, data, structures, sections, layout, index.name if index else None, index, rule)


def _single_row(data: bytes, structures: Mapping[str, Structure]) -> tuple[Section, ...]:
    """The whole file as one row, or nothing when it is too large or places fields from its end."""
    if not 0 < len(data) <= _MAX_SINGLE_ROW:
        return ()
    try:
        RowFormat(structures[FILE_LAYOUT], structures).read(data)
    except (WalkError, Unwalkable, KeyError, struct.error, ValueProblem):
        return ()
    return (Section(SINGLE_ROW, FILE_LAYOUT, 0, len(data), ((0, len(data)),), None, is_repeated=False, can_add_rows=False),)


def _check_sample(table: TableFile) -> None:
    for section in table.row_sections:
        step = max(1, len(section.spans) // _SAMPLE_ROWS)
        fmt = table.row_format(section.name)
        for start, end in (*section.spans[::step], *section.spans[-1:]):
            fmt.read(table.data[start:end])


class _SectionWalker(Walker):
    """Walks the top level of a file and keeps the span of every row, without walking rows whose place is known."""

    def __init__(
        self, data: bytes, structures: Mapping[str, Structure], sizes: Mapping[str, Mapping[int, int]], entries: Sequence[IndexEntry] | None
    ) -> None:
        super().__init__(data, structures, sizes)
        self.sections: list[Section] = []
        self._entries = entries
        self._depth = 0
        self._spans: list[Span] = []

    def _read(self, structure: Structure, row: StructureRow, pos: int, end: int | None, values: Values) -> int:
        if self._depth:
            return super()._read(structure, row, pos, end, values)
        self._spans = []
        after = self._place_rows(structure, row, pos, end, values)
        if after is None:
            after = super()._read(structure, row, pos, end, values)
        count = row.spec.count
        count_field = str(count.value) if count is not None and count.kind == "field" else None
        self.sections.append(Section(
            row.field.name, row.spec.name, pos, after, tuple(self._spans), count_field, count is not None,
            can_add_rows=row.spec.inner is None and self._is_own_count(structure, row),
        ))
        return after

    def _is_own_count(self, structure: Structure, row: StructureRow) -> bool:
        """True when the number of rows can change: up to an end, or a count no other field uses."""
        count = row.spec.count
        if count is None or count.kind == "until":
            return count is not None
        if count.kind != "field" or count.equals is not None:
            return False
        users = [
            other for other in self._plan(structure).rows
            if other.spec.count is not None and count.value in (other.spec.count.value, other.spec.count.equals, other.spec.inner)
        ]
        return len(users) == 1

    def _structure(self, structure: Structure, pos: int, outer_end: int | None) -> tuple[int, Values]:
        self._depth += 1
        try:
            end, values = super()._structure(structure, pos, outer_end)
        finally:
            self._depth -= 1
        if not self._depth:
            self._spans.append((pos, end))
        return end, values

    def _place_rows(self, structure: Structure, row: StructureRow, pos: int, end: int | None, values: Values) -> int | None:
        """The end of a counted list whose rows are placed without a walk, or None to walk it."""
        spec = row.spec
        if not spec.is_structure or spec.count is None or spec.count.kind != "field" or spec.inner is not None or spec.condition is not None:
            return None
        if self._plan(structure).summed:
            return None
        count = self._value(structure, row, str(spec.count.value), pos, values)
        size = self.structures[spec.name].size if spec.name in self.structures else None
        if size is not None and not size.is_variable and size.fixed:
            after = pos + count * size.fixed
            if after > (end if end is not None else self.size):
                return None
            self._spans = [(at, at + size.fixed) for at in range(pos, after, size.fixed)]
            return after
        spans = tiled_spans(self._entries, pos) if self._entries is not None else None
        if spans is None or len(spans) != count:
            return None
        self._spans = spans
        return spans[-1][1]
