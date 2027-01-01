"""Which files `--coverage` looks at: the ones it parses, and the tables no handler reads."""
from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

from api.bdo_api_helpers import _norm
from api.bdo_file_names import path_matcher
from bdo_models import PazEntry
from bdo_preview import PreviewHandler, get_handler, has_parsed_view, is_handled_file
from paz.na_copy import plain_name
from paz.table_rename import NEW_EXTENSION, OLD_EXTENSION

# Each table extension and the other one a patch can rename it to.
_OTHER_TABLE_EXTENSION = {NEW_EXTENSION: OLD_EXTENSION, OLD_EXTENSION: NEW_EXTENSION}


@dataclass(frozen=True)
class UnhandledTable:
    """A `.bss` / `.dbss` file that opens as raw hex.

    The renamed tables of client 3569 are not in here: their handlers know them
    under both names (`paz/table_rename.py`).

    `handler_exists_for` is the same file name under the other table
    extension when a handler reads that one, which points at a rename.
    """

    file: str
    handler_exists_for: str | None


def other_table_path(path: str) -> str | None:
    """`path` with `.bss` and `.dbss` swapped, or None for any other extension."""
    pure = PurePosixPath(path)
    other = _OTHER_TABLE_EXTENSION.get(pure.suffix.lower())
    return str(pure.with_suffix(other)) if other is not None else None


def parsed_handler(entry: PazEntry) -> PreviewHandler | None:
    """The handler that builds records for `entry`, or None for hex, text and image views."""
    path = Path(entry.internal_path)
    handler = get_handler(path.name, path.suffix)
    return handler if has_parsed_view(handler) else None


def matching_entries(entries: Iterable[PazEntry], pattern: str | None) -> list[PazEntry]:
    """The entries in path order, only those matching `pattern` when given."""
    in_order = sorted(entries, key=lambda e: e.internal_path)
    if not pattern:
        return in_order
    is_hit = path_matcher(pattern)
    return [entry for entry in in_order if is_hit(_norm(entry.internal_path))]


def coverage_targets(
    entries: Iterable[PazEntry],
    handler_for: Callable[[PazEntry], PreviewHandler | None] = parsed_handler,
) -> list[tuple[PazEntry, PreviewHandler]]:
    """Every entry with a parsed view and its handler, in the given order."""
    return [(entry, handler) for entry in entries if (handler := handler_for(entry)) is not None]


def unhandled_tables(
    entries: Iterable[PazEntry],
    is_handled: Callable[[str], bool] = is_handled_file,
) -> list[UnhandledTable]:
    """Every table no handler reads, in the given order.

    Textures, models and sounds without a handler are left out: a client has
    hundreds of thousands of them.
    """
    tables: list[UnhandledTable] = []
    for entry in entries:
        path = _norm(entry.internal_path)
        other_path = other_table_path(path)
        if other_path is None or is_handled(PurePosixPath(path).name):
            continue
        other_name = PurePosixPath(plain_name(other_path)).name
        tables.append(UnhandledTable(entry.internal_path, other_name if is_handled(other_name) else None))
    return tables
