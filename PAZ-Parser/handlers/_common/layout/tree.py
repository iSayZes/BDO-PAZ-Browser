"""One row of a table as a tree of its fields, each with its place in the row's bytes."""
from __future__ import annotations

from collections.abc import Iterator, Mapping
from dataclasses import dataclass, replace

from .model import OFFSET_FIELD, UNKNOWN_PREFIX, Structure
from .type_grammar import NUMBER_SIZES, STRING_HEADS, Count
from .walk_model import WalkError
from .walker import Plans, StructureRow, Values, Walker

# A run of `bytes` is one value, every other array a list of values.
_ONE_VALUE_ARRAYS = frozenset({"bytes", "char", "char16"})


@dataclass(frozen=True)
class Node:
    """A field, or an item of a list (its name is then its position). `start` and `end` are offsets in the row."""

    name: str
    # A number, string or unit type, or the structure's name.
    type_name: str
    start: int
    end: int
    children: tuple[Node, ...] = ()
    is_list: bool = False
    is_structure: bool = False
    is_text_ref: bool = False
    # Worked out from other fields or the file's layout: a count, an offset, a constant.
    is_derived: bool = False
    count: Count | None = None
    has_inner_count: bool = False
    # What the format doc says of the field.
    notes: str = ""

    @property
    def is_unknown(self) -> bool:
        return self.name.startswith((UNKNOWN_PREFIX, "padding_"))

    def child(self, name: str) -> Node | None:
        return next((node for node in self.children if node.name == name), None)


class TreeWalker(Walker):
    """Walks one structure and keeps a node for every value it reads."""

    def __init__(
        self,
        data: bytes,
        structures: Mapping[str, Structure],
        sizes_by_file: Mapping[str, Mapping[int, int]],
        plans: Plans | None = None,
    ) -> None:
        super().__init__(data, structures, sizes_by_file, plans)
        self._open: list[list[Node]] = [[]]
        self._derived: dict[str, frozenset[str]] = {}

    def read(self, structure: Structure) -> Node:
        """The whole of `data` as one `structure`. Raises WalkError when it is not."""
        end = self._structure(structure, 0, len(self.data))[0]
        if end != len(self.data):
            raise WalkError(structure.name, "(end)", end, f"the row ends at 0x{end:X}, its bytes at 0x{len(self.data):X}")
        return self._open[0][0]

    def _structure(self, structure: Structure, pos: int, outer_end: int | None) -> tuple[int, Values]:
        self._open.append([])
        end, values = super()._structure(structure, pos, outer_end)
        children = tuple(sorted(self._open.pop(), key=lambda node: node.start))
        siblings = self._open[-1]
        siblings.append(Node(str(len(siblings)), structure.name, pos, end, children, is_structure=True))
        return end, values

    def _read(self, structure: Structure, row: StructureRow, pos: int, end: int | None, values: Values) -> int:
        self._open.append([])
        after = super()._read(structure, row, pos, end, values)
        items = self._open.pop()
        spec = row.spec
        if spec.condition is not None and not self._holds(structure, row, spec.condition, pos, values):
            return after
        is_list = spec.count is not None and spec.name not in _ONE_VALUE_ARRAYS
        node = Node(
            row.field.name, spec.name, pos, after, tuple(items), is_list=is_list, is_structure=spec.is_structure,
            is_text_ref=row.field.is_text_ref, is_derived=row.field.name in self._derived_names(structure) or spec.constant is not None,
            count=spec.count, has_inner_count=spec.inner is not None, notes=row.field.notes,
        )
        if is_list and spec.name in NUMBER_SIZES:
            node = replace(node, children=_number_items(node, NUMBER_SIZES[spec.name]))
        elif spec.is_structure and not is_list:
            node = replace(node, children=items[0].children)
        self._open[-1].append(node)
        return after

    def _string(self, structure: Structure, row: StructureRow, pos: int, end: int | None) -> tuple[int, str]:
        after, text = super()._string(structure, row, pos, end)
        if row.spec.count is not None:
            siblings = self._open[-1]
            siblings.append(Node(str(len(siblings)), row.spec.name, pos, after))
        return after, text

    def _derived_names(self, structure: Structure) -> frozenset[str]:
        names = self._derived.get(structure.name)
        if names is None:
            names = frozenset(derived_names(self._plan(structure).rows))
            self._derived[structure.name] = names
        return names


def derived_names(rows: tuple[StructureRow, ...]) -> Iterator[str]:
    """The fields of a structure the serializer works out: counts, ends and offsets."""
    for row in rows:
        count = row.spec.count
        if count is not None and count.kind in ("field", "until"):
            yield str(count.value)
        if count is not None and count.equals is not None:
            yield count.equals
        if isinstance(row.spec.inner, str):
            yield row.spec.inner
        if OFFSET_FIELD.match(row.field.name) and row.spec.name in ("u32", "u64"):
            yield row.field.name


class _SizesToEnd(Mapping[int, int]):
    """What the offset companion says of a part it sizes, seen from one row: the part runs to the row's end."""

    def __init__(self, size: int) -> None:
        self._size = size

    def __getitem__(self, pos: int) -> int:
        if not 0 <= pos <= self._size:
            raise KeyError(pos)
        return self._size - pos

    def __iter__(self) -> Iterator[int]:
        return iter(range(self._size + 1))

    def __len__(self) -> int:
        return self._size + 1


def read_row(data: bytes, structure: Structure, structures: Mapping[str, Structure], plans: Plans | None = None) -> Node:
    """The tree of a row's bytes. Raises WalkError when they do not follow `structure`."""
    return TreeWalker(data, structures, _sizes_to_end(data, structures), plans).read(structure)


def read_leaf(
    data: bytes, structure: Structure, structures: Mapping[str, Structure], plans: Plans, path: tuple[str, ...]
) -> tuple[int, int, str] | None:
    """Start, end and type of the value at `path`, reading the row only up to it; None when the row has none.

    `path` leads through single structures, not into lists.
    """
    walker = _LeafWalker(data, structures, _sizes_to_end(data, structures), plans, path)
    try:
        walker._structure(structure, 0, len(data))
    except _Found as found:
        return found.start, found.end, found.type_name
    return None


class _Found(Exception):
    def __init__(self, start: int, end: int, type_name: str) -> None:
        self.start = start
        self.end = end
        self.type_name = type_name


class _LeafWalker(Walker):
    def __init__(
        self, data: bytes, structures: Mapping[str, Structure], sizes: Mapping[str, Mapping[int, int]], plans: Plans, target: tuple[str, ...]
    ) -> None:
        super().__init__(data, structures, sizes, plans)
        self._target = target
        self._path: tuple[str, ...] = ()

    def _read(self, structure: Structure, row: StructureRow, pos: int, end: int | None, values: Values) -> int:
        outer = self._path
        self._path = (*outer, row.field.name)
        after = super()._read(structure, row, pos, end, values)
        if self._path == self._target:
            raise _Found(pos, after, row.spec.name)
        self._path = outer
        return after


def _sizes_to_end(data: bytes, structures: Mapping[str, Structure]) -> dict[str, Mapping[int, int]]:
    to_end = _SizesToEnd(len(data))
    return {s.size.external: to_end for s in structures.values() if s.size is not None and s.size.external}


def leaves(node: Node, path: tuple[str, ...] = ()) -> Iterator[tuple[tuple[str, ...], Node]]:
    """Every value under `node` with its path."""
    if not node.children and not node.is_list and not node.is_structure:
        yield path, node
    for child in node.children:
        yield from leaves(child, (*path, child.name))


def is_string(node: Node) -> bool:
    return node.type_name in STRING_HEADS and not node.is_list


def _number_items(node: Node, size: int) -> tuple[Node, ...]:
    return tuple(
        Node(str(index), node.type_name, at, at + size, is_text_ref=node.is_text_ref, is_derived=node.is_derived)
        for index, at in enumerate(range(node.start, node.end, size))
    )
