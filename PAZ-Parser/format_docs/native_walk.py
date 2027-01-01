"""Walks a file with `_bdo_native.walk_layout` when it is installed, else with `walker.py`.

`handlers/_common/layout/walker.py` is the reference and the only one that says why a file does not
fit. The Rust walk (`PAZ-Parser/native/src/layout_walk.rs`) only tells that it
does not, so a layout that breaks costs a Python walk just when its reason is read.
"""
from __future__ import annotations

from collections.abc import Mapping

from paz import native_backend

from _common.layout import walker
from _common.layout.model import UNKNOWN_PREFIX, Structure
from _common.layout.walk_model import FieldBytes, FileFit, RowStats, Unwalkable

from _common.layout.native_plan import LayoutPlan, plan_layout

SizesByFile = Mapping[str, Mapping[int, int]]


class NativeBreak(Exception):
    """The Rust walk found bytes that do not follow the layout; `walker.walk_file` names the place."""


def walk_file(
    name: str, data: bytes, top: Structure, structures: Mapping[str, Structure], sizes_by_file: SizesByFile
) -> tuple[FileFit, dict[int, int]]:
    """`walker.walk_file`, which also raises `NativeBreak` in place of its `WalkError`."""
    walk_layout = native_backend.WALK_LAYOUT
    if walk_layout is None:
        return walker.walk_file(name, data, top, structures, sizes_by_file)
    files = tuple(sizes_by_file)
    try:
        plan = plan_layout(top, structures, files)
        totals = walk_layout(data, plan.structures, [dict(sizes_by_file[file]) for file in files], len(plan.row_keys))
    except (Unwalkable, NotImplementedError, OverflowError):
        # A form or number the Rust walk does not take: the Python one follows it or says why not.
        return walker.walk_file(name, data, top, structures, sizes_by_file)
    if totals is None:
        raise NativeBreak(name)
    rows, row_sizes, found_sizes = totals
    stats = {plan.names[index]: RowStats(*sizes) for index, sizes in row_sizes}
    return FileFit(name, len(data), stats, _field_bytes(plan, rows)), found_sizes


def _field_bytes(plan: LayoutPlan, rows: list[tuple[int, int]]) -> tuple[FieldBytes, ...]:
    """The bytes per field; two rows of a structure with the same field name count as one field."""
    covered: dict[tuple[str, str], int] = {}
    for row_id, size in rows:
        key = plan.row_keys[row_id]
        covered[key] = covered.get(key, 0) + size
    return tuple(
        FieldBytes(structure, field, not field.startswith(UNKNOWN_PREFIX), size) for (structure, field), size in covered.items()
    )
