"""Changes to one row's bytes: a value, or an item added to or removed from a list.

Every change gives new bytes, read again by the row's layout before they are
returned. Bytes the change does not touch, unknown fields included, are copied.
"""
from __future__ import annotations

import struct
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field

from .model import Structure
from .tree import Node, is_string, read_row
from .type_grammar import NUMBER_SIZES
from .values import (
    NUMBER_FORMATS,
    ValueProblem,
    decode_chars,
    decode_string,
    encode_chars,
    encode_hex,
    encode_number,
    encode_string,
    number_text,
)
from .walk_model import Unwalkable, WalkError
from .walker import Plans, Walker

Path = Sequence[str]


@dataclass(frozen=True)
class RowFormat:
    """The structure of a table's rows with every structure it names."""

    structure: Structure
    structures: Mapping[str, Structure]
    # Parsed once and used for every row.
    plans: Plans = field(default_factory=dict, compare=False, repr=False)

    def read(self, data: bytes) -> Node:
        """The tree of a row. Raises ValueProblem when the bytes do not follow the layout."""
        try:
            return read_row(data, self.structure, self.structures, self.plans)
        except (WalkError, Unwalkable) as ex:
            raise ValueProblem("rowBroken", message=ex) from ex


def find_node(row: Node, path: Path) -> Node:
    """The node at `path`. Raises ValueProblem when the row has none."""
    node: Node | None = row
    for name in path:
        node = node.child(name) if node is not None else None
    if node is None:
        raise ValueProblem("noField", field=".".join(path))
    return node


def value_text(node: Node, data: bytes) -> str:
    """The value of a leaf as text; `data` is the whole row."""
    raw = data[node.start : node.end]
    if is_string(node):
        return decode_string(node.type_name, raw)
    if node.type_name in NUMBER_SIZES:
        return number_text(node.type_name, raw)
    return raw.hex(" ") if node.type_name == "bytes" else decode_chars(node.type_name, raw)


def set_value(fmt: RowFormat, data: bytes, path: Path, text: str) -> bytes:
    node = find_node(fmt.read(data), path)
    if node.children or node.is_list or node.is_structure or node.is_derived:
        raise ValueProblem("notEditable", field=".".join(path))
    raw = data[node.start : node.end]
    if value_text(node, data) == text:
        return data
    return _checked(fmt, _spliced(data, [(node.start, node.end, _encoded(node, raw, text))]))


def set_bytes(fmt: RowFormat, data: bytes, path: Path, raw: bytes) -> bytes:
    """Put `raw`, the bytes of the same field of another copy of the row, at `path`.

    A list comes with its items, so the counts next to it follow.
    """
    row = fmt.read(data)
    node = find_node(row, path)
    changed = _spliced(data, [(node.start, node.end, raw)])
    if len(raw) != node.end - node.start and node.is_list:
        items = _item_count(fmt, node, raw)
        parent = find_node(row, path[:-1])
        if len(_twins(parent, node)) > 1:
            raise ValueProblem("sharedCount")
        changed = _spliced(data, [(node.start, node.end, raw), *_count_edits(parent, node, items)])
    return _checked(fmt, changed)


def can_resize(parent: Node, node: Node) -> bool:
    """True for a list whose items can be added and removed."""
    if not node.is_list or node.count is None or node.has_inner_count:
        return False
    if node.count.kind == "field":
        return parent.child(str(node.count.value)) is not None
    return node.count.kind == "while" or (node.count.kind == "until" and node.count.value == "end")


def add_item(fmt: RowFormat, data: bytes, path: Path, template: bytes | None = None) -> bytes:
    """Add a copy of the last item to the list at `path`; `template` is the item for an empty list."""

    def grown(items: Sequence[bytes]) -> list[bytes]:
        if not items and template is None:
            raise ValueProblem("emptyList")
        return [*items, items[-1] if items else template or b""]

    return _with_items(fmt, data, path, grown)


def remove_item(fmt: RowFormat, data: bytes, path: Path, index: int) -> bytes:
    def shrunk(items: Sequence[bytes]) -> list[bytes]:
        if not 0 <= index < len(items):
            raise ValueProblem("noField", field=f"{'.'.join(path)}.{index}")
        return [*items[:index], *items[index + 1 :]]

    return _with_items(fmt, data, path, shrunk)


def _with_items(fmt: RowFormat, data: bytes, path: Path, change: Callable[[Sequence[bytes]], list[bytes]]) -> bytes:
    """`data` with `change` made to the items of the list at `path`, and of every list that shares its count."""
    row = fmt.read(data)
    node = find_node(row, path)
    parent = find_node(row, path[:-1])
    if not can_resize(parent, node):
        raise ValueProblem("fixedList")
    edits: list[tuple[int, int, bytes]] = []
    count = 0
    for twin in _twins(parent, node):
        items = change([data[item.start : item.end] for item in twin.children])
        count = len(items)
        edits.append((twin.start, twin.end, b"".join(items)))
    return _checked(fmt, _spliced(data, [*edits, *_count_edits(parent, node, count)]))


def _twins(parent: Node, node: Node) -> list[Node]:
    """`node` and the other lists of `parent` with the same count field."""
    if node.count is None or node.count.kind != "field":
        return [node]
    twins = [
        other for other in parent.children
        if other.count is not None and other.count.kind == "field" and other.count.value == node.count.value
    ]
    if any(not twin.is_list or twin.has_inner_count for twin in twins):
        raise ValueProblem("sharedCount")
    return twins


def _count_edits(parent: Node, node: Node, count: int) -> list[tuple[int, int, bytes]]:
    if node.count is None or node.count.kind != "field":
        return []
    names = [str(node.count.value), *([node.count.equals] if node.count.equals else [])]
    nodes = [found for name in names if (found := parent.child(name)) is not None]
    return [(found.start, found.end, encode_number(found.type_name, str(count))) for found in nodes]


def _item_count(fmt: RowFormat, node: Node, raw: bytes) -> int:
    """How many items of the list `node` the bytes `raw` hold."""
    if node.type_name in NUMBER_SIZES:
        return len(raw) // NUMBER_SIZES[node.type_name]
    count = at = 0
    while at < len(raw):
        if node.is_structure:
            at += _structure_size(fmt, node.type_name, raw[at:])
        else:
            head = struct.unpack_from("<BI", raw, at)[1] + 5 if node.type_name == "pstr" else None
            unit = 1 if node.type_name == "str8" else 2
            at += head if head is not None else struct.unpack_from("<Q", raw, at)[0] * unit + 8
        count += 1
    return count


def _structure_size(fmt: RowFormat, name: str, raw: bytes) -> int:
    size = Walker(raw, fmt.structures, {})._structure(fmt.structures[name], 0, len(raw))[0]
    if size == 0:
        raise ValueProblem("fixedList")
    return size


def _encoded(node: Node, raw: bytes, text: str) -> bytes:
    if is_string(node):
        return encode_string(node.type_name, text, is_wide=node.type_name == "pstr" and bool(raw[0]))
    if node.type_name in NUMBER_FORMATS:
        return encode_number(node.type_name, text)
    if node.type_name == "bytes":
        return encode_hex(text, len(raw))
    return encode_chars(node.type_name, text, len(raw))


def _spliced(data: bytes, edits: Sequence[tuple[int, int, bytes]]) -> bytes:
    for start, end, new in sorted(edits, key=lambda edit: edit[0], reverse=True):
        data = data[:start] + new + data[end:]
    return data


def _checked(fmt: RowFormat, data: bytes) -> bytes:
    fmt.read(data)
    return data
