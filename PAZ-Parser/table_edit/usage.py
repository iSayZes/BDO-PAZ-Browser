"""Finds the rows of other tables that hold a key: "Where is it used" in the Edit tab.

It looks for the key's bytes in every table with a link to the key's table and
reads only the rows those bytes are in, so no index has to be built or kept.
"""
from __future__ import annotations

import re
from bisect import bisect_right
from collections.abc import Callable, Collection, Iterator
from dataclasses import dataclass

from _common.layout.links import PAIR_SIGN, linked_fields, pair_key
from _common.layout.row_edit import value_text
from _common.layout.table_file import Section, TableFile
from _common.layout.tree import leaves
from _common.layout.type_grammar import NUMBER_SIZES, parse_type
from _common.layout.values import ValueProblem

from .row_link import field_name

# Rows read per table; a small key is in many rows by chance.
_MAX_ROWS_READ = 3000
_PAIR_SIZE = 4


@dataclass(frozen=True)
class Usage:
    path: str
    section: str
    row: int
    field: str


def find_usage(
    kind: str, key: int, paths: Callable[[str], str | None], open_table: Callable[[str], TableFile], limit: int
) -> tuple[list[Usage], bool]:
    """Up to `limit` uses of `key`, and whether there may be more.

    `paths` gives the internal path of a file name, or None when the client
    lacks it; `open_table` opens the table at a path.
    """
    found: list[Usage] = []
    is_cut = False
    for file, fields in linked_fields(kind).items():
        path = paths(file)
        if path is None or file.rpartition(".")[0].endswith("offset"):
            continue
        try:
            table = open_table(path)
        except ValueProblem:
            # No layout reads this client's version of the table.
            continue
        for section in table.row_sections:
            rows, is_full = _candidates(table, section, _patterns(table, fields, key))
            is_cut |= not is_full
            for row in rows:
                for field in _fields_with(table, section.name, row, fields, str(key)):
                    if len(found) == limit:
                        return found, True
                    found.append(Usage(path, section.name, row, field))
    return found, is_cut


def _patterns(table: TableFile, fields: Collection[str], key: int) -> set[bytes]:
    """The bytes of `key` in each width the linked fields have. The two u16 of a pair make up the u32 key."""
    sizes: set[int] = {_PAIR_SIZE for field in fields if PAIR_SIGN in field}
    for structure in table.structures.values():
        for field in structure.fields:
            spec = parse_type(field.type_text) if field.name in fields else None
            if spec is not None and not isinstance(spec, str) and spec.name in NUMBER_SIZES:
                sizes.add(NUMBER_SIZES[spec.name])
    return {key.to_bytes(size, "little") for size in sizes if key < 1 << (8 * size)}


def _candidates(table: TableFile, section: Section, patterns: set[bytes]) -> tuple[list[int], bool]:
    """The rows of `section` that hold one of `patterns`, and whether those are all."""
    starts = [start for start, _end in section.spans]
    rows: set[int] = set()
    for pattern in patterns:
        for match in re.finditer(b"(?=" + re.escape(pattern) + b")", memoryview(table.data)[section.start : section.end]):
            rows.add(bisect_right(starts, section.start + match.start()) - 1)
            if len(rows) >= _MAX_ROWS_READ:
                return sorted(rows), False
    return sorted(rows), True


def _fields_with(table: TableFile, section: str, row: int, fields: Collection[str], value: str) -> Iterator[str]:
    data = table.row_bytes(section, row)
    seconds = dict(field.split(PAIR_SIGN) for field in fields if PAIR_SIGN in field)
    nodes = dict(leaves(table.row_format(section).read(data)))
    for path, node in nodes.items():
        if node.type_name not in NUMBER_SIZES:
            continue
        name = field_name(path)
        second = nodes.get((*path[:-1], seconds[name])) if name in seconds else None
        if second is not None:
            found = str(pair_key(int(value_text(node, data)), int(value_text(second, data))))
        elif name in fields:
            found = value_text(node, data)
        else:
            continue
        if found == value:
            yield ".".join(path)
