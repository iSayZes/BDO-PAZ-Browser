"""Where the rows of a table start and end, found by walking it with its format doc's layout.

The core passes `_bdo_native.layout_places` (`paz/native_backend.py`) where it
is installed: the 200 MB `itemenchant.dbss` takes 15 seconds in Python and 0.2
with it. `walker.py` is the reference, and walks every file the native version
does not follow.
"""
from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from typing import Any

from .model import FILE_LAYOUT, Structure
from .native_plan import plan_layout
from .offset_index import Span
from .table_file import STRING_TABLE
from .walk_model import Unwalkable
from .walker import Values, Walker

# One list per structure around the rows, in file order.
RowGroups = list[list[Span]]
# (data, planned structures, row count, depth) -> (structure index, start, end) per row, or None when it breaks.
NativePlaces = Callable[[bytes, Sequence[Any], int, int], list[list[tuple[int, int, int]]] | None]


def row_places(data: bytes, structures: Mapping[str, Structure], depth: int, native: NativePlaces | None = None) -> RowGroups:
    """The spans of the structures `depth` levels below the file, without its string table.

    `depth` 1 is the rows of the file itself, all in one group. Raises
    WalkError or Unwalkable when the layout does not read `data` to its end.
    """
    groups = None if native is None else _native_places(native, data, structures, depth)
    return groups if groups is not None else _python_places(data, structures, depth)


def _native_places(native: NativePlaces, data: bytes, structures: Mapping[str, Structure], depth: int) -> RowGroups | None:
    """None when Python has to walk the file: for a form the native walk lacks, or for why it broke."""
    try:
        plan = plan_layout(structures[FILE_LAYOUT], structures, ())
        groups = native(data, plan.structures, len(plan.row_keys), depth)
    except (Unwalkable, NotImplementedError, OverflowError):
        return None
    if groups is None:
        return None
    return [[(start, end) for index, start, end in group if plan.names[index] != STRING_TABLE] for group in groups]


def _python_places(data: bytes, structures: Mapping[str, Structure], depth: int) -> RowGroups:
    finder = _PlaceFinder(data, structures, depth)
    finder.walk_top(structures[FILE_LAYOUT])
    return finder.groups


class _PlaceFinder(Walker):
    def __init__(self, data: bytes, structures: Mapping[str, Structure], depth: int) -> None:
        super().__init__(data, structures, {})
        self.groups: RowGroups = [[]] if depth == 1 else []
        self._wanted = depth
        self._depth = 0

    def _structure(self, structure: Structure, pos: int, outer_end: int | None) -> tuple[int, Values]:
        self._depth += 1
        depth = self._depth
        if depth == self._wanted - 1:
            self.groups.append([])
        try:
            end, values = super()._structure(structure, pos, outer_end)
        finally:
            self._depth -= 1
        if depth == self._wanted and structure.name != STRING_TABLE:
            self.groups[-1].append((pos, end))
        return end, values
