"""Fields whose number stands for a named value: the names, per range of layouts.

`handlers/_layouts/enums.json` holds them, compiled from the value tables of
the format docs (`format_docs/enum_fields.py`).
"""
from __future__ import annotations

import json
from collections.abc import Mapping
from functools import cache

from .store import ENUMS_FILE, LAYOUTS_DIR


def names_of(file: str, field: str, layout: int) -> Mapping[int, str]:
    """Value -> name of the field `field` of the game file named `file`, as its layout `layout` numbers them."""
    return next(
        (names for first, last, names in _enums().get((file.lower(), field), ()) if first <= layout and (last is None or layout <= last)),
        {},
    )


@cache
def _enums() -> Mapping[tuple[str, str], tuple[tuple[int, int | None, Mapping[int, str]], ...]]:
    """(file name, field) -> (first layout, last layout, names)."""
    try:
        data = json.loads((LAYOUTS_DIR / ENUMS_FILE).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}
    return {
        (file, field): tuple((first, last, {int(value): name for value, name in names.items()}) for first, last, names in ranges)
        for file, fields in data.items()
        for field, ranges in fields.items()
    }
