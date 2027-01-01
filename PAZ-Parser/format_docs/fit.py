"""Finds which layout a client's files fit, newest first."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from functools import partial

from _common.layout import walker
from _common.layout.model import FILE_LAYOUT, Layout, Structure, companion_key, resolved_structures, sized_by_fields
from _common.layout.type_grammar import parse_type
from _common.layout.walk_model import FileFit, LayoutFit, LayoutMiss, WalkError

from paz.table_rename import are_tables_renamed

from .native_walk import NativeBreak, walk_file

# Per offset file, the structures it was walked by with what the walk gave.
OffsetWalks = dict[str, tuple[tuple[Structure, ...], FileFit, dict[int, int]]]


def top_structure(structures: Mapping[str, Structure], file: str) -> Structure | None:
    """The table a file starts with: its own ``### `file` `` heading, else `### File Layout`."""
    return structures.get(companion_key(file)) or structures.get(FILE_LAYOUT)


def fit_layouts(layouts: Sequence[Layout], files: Mapping[str, bytes]) -> LayoutFit | tuple[LayoutMiss, ...]:
    """The newest layout every file walks to its end by, or why each layout failed.

    Raises `Unwalkable` when a layout holds a form a walk cannot follow.
    """
    misses: list[LayoutMiss] = []
    offset_walks: OffsetWalks = {}
    for index, layout in enumerate(layouts):
        result = _fit_layout(layout.number, resolved_structures(layouts, index), files, offset_walks)
        if isinstance(result, LayoutFit):
            return result
        misses.append(result)
    return tuple(misses)


def fit_layout(layouts: Sequence[Layout], number: int, files: Mapping[str, bytes]) -> LayoutFit | LayoutMiss:
    """`files` walked by layout `number` alone, for a client already known to fit it."""
    index = next(index for index, layout in enumerate(layouts) if layout.number == number)
    return _fit_layout(number, resolved_structures(layouts, index), files, {})


def _fit_layout(
    number: int, structures: Mapping[str, Structure], files: Mapping[str, bytes], offset_walks: OffsetWalks
) -> LayoutFit | LayoutMiss:
    if are_tables_renamed():
        # Such a client ships no offset files: the rows end where their fields do.
        structures = {name: sized_by_fields(structure) for name, structure in structures.items()}
    order = _walk_order(structures, files)
    sizes_by_file: dict[str, dict[int, int]] = {}
    fits: dict[str, FileFit] = {}
    for name in order:
        top = top_structure(structures, name)
        if top is None:
            missing = WalkError(FILE_LAYOUT, "(none)", 0, "the layout has no table for this file")
            return LayoutMiss(number, name, partial(_known_error, missing))
        try:
            fit, sizes = _walk_once(name, files[name], top, structures, sizes_by_file, offset_walks)
        except WalkError as error:
            return LayoutMiss(number, name, partial(_known_error, error))
        except NativeBreak:
            return LayoutMiss(number, name, partial(_python_error, name, files[name], top, structures, sizes_by_file))
        fits[name] = fit
        sizes_by_file[name] = sizes
    return LayoutFit(number, tuple(fits[name] for name in files))


def _known_error(error: WalkError) -> WalkError:
    return error


def _python_error(
    name: str, data: bytes, top: Structure, structures: Mapping[str, Structure], sizes_by_file: Mapping[str, Mapping[int, int]]
) -> WalkError:
    """Where the Python walk breaks in a file the Rust walk found not to fit."""
    try:
        walker.walk_file(name, data, top, structures, sizes_by_file)
    except WalkError as error:
        return error
    raise RuntimeError(f"{name}: the Rust walk breaks where the Python walk fits")


def _walk_order(structures: Mapping[str, Structure], files: Mapping[str, bytes]) -> list[str]:
    """The files that size structures of others first, then the smallest first.

    A layout fits only when every file does, so a small file that breaks saves
    the walk of a large one.
    """
    sizing = {
        companion_key(structure.size.external)
        for structure in structures.values()
        if structure.size is not None and structure.size.external
    }
    return sorted(files, key=lambda name: (companion_key(name) not in sizing, len(files[name])))


def _walk_once(
    name: str, data: bytes, top: Structure, structures: Mapping[str, Structure], sizes_by_file: Mapping[str, Mapping[int, int]],
    offset_walks: OffsetWalks,
) -> tuple[FileFit, dict[int, int]]:
    """`walk_file`, or the walk an earlier layout did of an offset file it reads by the same structures."""
    if companion_key(name) not in structures:
        return walk_file(name, data, top, structures, sizes_by_file)
    used = _used_structures(top, structures)
    if any(structure.size is not None and structure.size.external for structure in used):
        return walk_file(name, data, top, structures, sizes_by_file)
    earlier = offset_walks.get(name)
    if earlier is not None and earlier[0] == used:
        return earlier[1], earlier[2]
    fit, sizes = walk_file(name, data, top, structures, sizes_by_file)
    offset_walks[name] = (used, fit, sizes)
    return fit, sizes


def _used_structures(top: Structure, structures: Mapping[str, Structure]) -> tuple[Structure, ...]:
    """`top` and every structure its fields name, directly or through another one."""
    used = {top.name: top}
    queue = [top]
    while queue:
        for field in queue.pop().fields:
            spec = parse_type(field.type_text)
            element = None if isinstance(spec, str) or not spec.is_structure else structures.get(spec.name)
            if element is not None and element.name not in used:
                used[element.name] = element
                queue.append(element)
    return tuple(used.values())
