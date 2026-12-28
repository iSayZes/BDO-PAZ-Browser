"""A value of a row that is the key of another table's row, in one field or in a pair of fields."""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from _common.layout.links import LinkTarget, link_of, pair_key, pair_of, pair_parts
from _common.layout.row_edit import find_node, value_text
from _common.layout.tree import Node

from .draft import Path, RowId, TableDraft


@dataclass(frozen=True)
class RowLink:
    target: LinkTarget
    # The field that holds the key, or the two fields of a pair in file order.
    paths: tuple[Path, ...]
    value: int

    def values_for(self, key: int) -> Sequence[tuple[Path, str]]:
        """What to put in each field to point at `key`."""
        parts = (key,) if len(self.paths) == 1 else pair_parts(key)
        return [(path, str(part)) for path, part in zip(self.paths, parts)]


def link_at(file: str, parent: Node, node: Node, path: Path, data: bytes) -> RowLink | None:
    """The link of the number `node` at `path`, or None. `parent` holds it, `data` is the whole row."""
    field = field_name(path)
    target = link_of(file, field)
    if target is not None:
        return RowLink(target, (path,), int(value_text(node, data)))
    pair = pair_of(file, field)
    if pair is None:
        return None
    target, names = pair
    first, second = (parent.child(name) for name in names)
    if first is None or second is None:
        # Another structure of the file has a field of this name on its own.
        return None
    value = pair_key(int(value_text(first, data)), int(value_text(second, data)))
    return RowLink(target, tuple((*path[:-1], name) for name in names), value)


def row_link(draft: TableDraft, section: str, row: RowId, path: Path) -> RowLink | None:
    """The link of the field at `path` of a draft's row, or None."""
    data = draft.row(section, row)
    parent = find_node(draft.format(section).read(data), path[:-1])
    node = parent.child(path[-1])
    return link_at(draft.table.name, parent, node, path, data) if node is not None else None


def field_name(path: Path) -> str:
    """The name of the field a value belongs to; an item of a list has the list's."""
    return next((part for part in reversed(path) if not part.isdigit()), "")
