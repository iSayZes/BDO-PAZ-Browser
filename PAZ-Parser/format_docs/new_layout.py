"""What a doc's newest layout changes for the clients checked before it was added.

A Clients row holds the hash of the layouts its client was read against
(`fingerprint.py`). When that is the hash of the doc's layouts without the newest
one, the client's result still stands and only the newest layout is untried.
"""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import replace

from _common.layout.model import Layout, Structure, resolved_structures
from _common.layout.walk_model import LayoutFit

from .doc_checks import structure_types
from .fingerprint import layouts_fingerprint


def is_only_newest_untried(layouts: Sequence[Layout], files: Sequence[str], fingerprint: str) -> bool:
    """True when `fingerprint` stands for `layouts` before the newest one was added."""
    return len(layouts) > 1 and layouts_fingerprint(layouts_before_newest(layouts), files) == fingerprint


def layouts_before_newest(layouts: Sequence[Layout]) -> tuple[Layout, ...]:
    """The layouts as the doc held them while the second one was the newest.

    An older layout lists only what differs from the next newer one, so the
    second gets back the structures it shares with the newest.
    """
    previous = layouts[1]
    structures = resolved_structures(layouts, 1)
    used = _used_names(structures)
    full = tuple(structure for structure in structures.values() if structure.name in used)
    return (replace(previous, structures=full), *layouts[2:])


def reads_a_change(fit: LayoutFit, layouts: Sequence[Layout]) -> bool:
    """True when `fit` read a structure the second of `layouts` has in another form than the first.

    Without one, as in a table with no rows, both layouts read the same bytes the same way.
    """
    changed = layouts[1].structures
    if any(structure.is_top_level for structure in changed):
        return True
    return any(structure.name in file.rows for file in fit.files for structure in changed)


def layouts_read_alike(fit: LayoutFit, layouts: Sequence[Layout]) -> tuple[int, ...]:
    """The layouts, from the one of `fit` to older ones, that read its files the same way.

    More than one when the files hold none of the structures that changed between them, such as a table with no rows.
    """
    first = next(index for index, layout in enumerate(layouts) if layout.number == fit.layout)
    last = first
    while last + 1 < len(layouts) and not reads_a_change(fit, layouts[last:]):
        last += 1
    return tuple(layout.number for layout in layouts[first : last + 1])


def _used_names(structures: Mapping[str, Structure]) -> frozenset[str]:
    """The top-level tables and every structure a Type cell reaches from them."""
    pending = [name for name, structure in structures.items() if structure.is_top_level]
    used: set[str] = set()
    while pending:
        name = pending.pop()
        if name in used or name not in structures:
            continue
        used.add(name)
        pending.extend(structure_types(structures[name]))
    return frozenset(used)
