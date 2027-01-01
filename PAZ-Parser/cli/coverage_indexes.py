"""The lookup indexes that come out empty on a client, and whether that is a fault.

An index without entries leaves names and icons out of other tables, and no
file fails for it. An old client has empty indexes too, for the tables it does
not ship yet, so each one gets its cause.
"""
from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass
from enum import Enum
from pathlib import PurePosixPath

from _common.lookup_builders import INDEX_SPECS, IndexSpec
from _common.lookup_index import index_size, is_index_loaded
from api.bdo_file_names import path_matcher

from .coverage_targets import other_table_path


class EmptyCause(Enum):
    """Why an index has no entries. The values are the `cause` of the JSON report."""

    # A source table is there under its other extension only.
    RENAMED_TABLE = "renamed_table"
    # The source tables are there, but reading or parsing one failed.
    UNREADABLE_TABLE = "unreadable_table"
    # A table is there, but its offset companion is not and the app cannot build it.
    MISSING_OFFSET_TABLE = "missing_offset_table"
    # The client does not ship a source table.
    MISSING_TABLE = "missing_table"
    # The source tables parse and hold nothing for this index.
    NO_ENTRIES = "no_entries"


_FAULTS = frozenset({EmptyCause.RENAMED_TABLE, EmptyCause.UNREADABLE_TABLE, EmptyCause.MISSING_OFFSET_TABLE})
_OFFSET_SUFFIX = "offset"


@dataclass(frozen=True)
class EmptyIndex:
    """An index without entries. `tables` are the file names of the source tables behind `cause`."""

    kind: str
    cause: EmptyCause
    tables: tuple[str, ...]

    @property
    def is_fault(self) -> bool:
        """False when a client that reads without errors can have this index empty too."""
        return self.cause in _FAULTS


@dataclass(frozen=True)
class SourceTables:
    """What the run knows about the client's tables, by PAZ path."""

    exists: Callable[[str], bool]
    # The files that failed in this run, NA copies under their plain name.
    failed: frozenset[str] = frozenset()

    def has_other_extension(self, path: str) -> bool:
        other = other_table_path(path)
        return other is not None and self.exists(other)

    def has_base_table(self, path: str) -> bool:
        """True for a missing offset companion (`questoffset.dbss`) whose table is there under either extension."""
        pure = PurePosixPath(path)
        if not pure.stem.endswith(_OFFSET_SUFFIX):
            return False
        base = str(pure.with_stem(pure.stem.removesuffix(_OFFSET_SUFFIX)))
        return self.exists(base) or self.has_other_extension(base)

    def is_failed(self, path: str) -> bool:
        return path in self.failed or other_table_path(path) in self.failed


def empty_cause(spec: IndexSpec, is_built: bool, tables: SourceTables) -> tuple[EmptyCause, tuple[str, ...]]:
    """Why the index of `spec` is empty, and the PAZ paths of the tables behind it."""
    source_sets = [paths for paths in (spec.sources, spec.older_sources) if paths]
    present = next((paths for paths in source_sets if all(tables.exists(path) for path in paths)), None)
    if present is None:
        return _missing_cause(source_sets, tables)
    # Some builders skip the rows they cannot read, so a broken table can give
    # a built index without entries.
    failed = tuple(path for path in present if tables.is_failed(path))
    if failed or not is_built:
        return EmptyCause.UNREADABLE_TABLE, failed or present
    return EmptyCause.NO_ENTRIES, present


def _missing_cause(
    source_sets: Iterable[tuple[str, ...]], tables: SourceTables
) -> tuple[EmptyCause, tuple[str, ...]]:
    missing = tuple(path for paths in source_sets for path in paths if not tables.exists(path))
    renamed = tuple(path for path in missing if tables.has_other_extension(path))
    if renamed:
        return EmptyCause.RENAMED_TABLE, renamed
    offsets = tuple(path for path in missing if tables.has_base_table(path))
    if offsets:
        return EmptyCause.MISSING_OFFSET_TABLE, offsets
    return EmptyCause.MISSING_TABLE, missing


def specs_for_pattern(specs: Iterable[IndexSpec], pattern: str | None) -> list[IndexSpec]:
    """The indexes built from a table that matches `pattern` under either extension, or all without a pattern."""
    if not pattern:
        return list(specs)
    is_hit = path_matcher(pattern)

    def is_source_hit(path: str) -> bool:
        other = other_table_path(path)
        return is_hit(path) or (other is not None and is_hit(other))

    return [spec for spec in specs if any(is_source_hit(path) for path in (*spec.sources, *spec.older_sources))]


def empty_indexes(
    tables: SourceTables, pattern: str | None = None, specs: Iterable[IndexSpec] = INDEX_SPECS
) -> list[EmptyIndex]:
    """The loaded client's indexes without entries, faults first."""
    found: list[EmptyIndex] = []
    for spec in specs_for_pattern(specs, pattern):
        if index_size(spec.kind) > 0:
            continue
        cause, paths = empty_cause(spec, is_index_loaded(spec.kind), tables)
        found.append(EmptyIndex(spec.kind.value, cause, tuple(PurePosixPath(path).name for path in paths)))
    return sorted(found, key=lambda index: not index.is_fault)
