"""Edits that derive the option runs of one client range from those of another.

Every edit returns new runs. A field is named once per layout, apart from the
`unknown_<offset>` names no edit targets, and an edit of a name no run holds
raises ValueError.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import replace

from .runs import Run, RunField


Runs = tuple[Run, ...]


def without(runs: Sequence[Run], *names: str) -> Runs:
    """`runs` less the named fields, and less a run no field is left of."""
    _check_names(runs, names)
    kept = (Run(run.sheet, tuple(field for field in run.fields if field.name not in names)) for run in runs)
    return tuple(run for run in kept if run.fields)


def without_span(runs: Sequence[Run], first: str, last: str) -> Runs:
    """`runs` less every field from `first` to `last`, both of one run."""
    fields = next((run.fields for run in runs if any(field.name == first for field in run.fields)), ())
    names = [field.name for field in fields]
    if first not in names or last not in names[names.index(first):]:
        raise ValueError(f"no run holds `{first}` to `{last}`")
    return without(runs, *names[names.index(first) : names.index(last) + 1])


def before(runs: Sequence[Run], name: str, *added: RunField) -> Runs:
    """`runs` with `added` in front of the field called `name`."""
    _check_names(runs, (name,))
    return tuple(
        Run(run.sheet, tuple(new for field in run.fields for new in ((*added, field) if field.name == name else (field,))))
        for run in runs
    )


def changed(runs: Sequence[Run], name: str, **changes: str) -> Runs:
    """`runs` with other attributes (`fmt`, `count`, `list_fmt`) on the field called `name`."""
    _check_names(runs, (name,))
    return tuple(
        Run(run.sheet, tuple(replace(field, **changes) if field.name == name else field for field in run.fields))
        for run in runs
    )


def _check_names(runs: Sequence[Run], names: Sequence[str]) -> None:
    held = [field.name for run in runs for field in run.fields]
    for name in names:
        if held.count(name) != 1:
            raise ValueError(f"`{name}` is in the runs {held.count(name)} times")
