"""Parses the files of a coverage report, for `--coverage` and the report button in the Settings."""
from __future__ import annotations

import time
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Protocol

from api.bdo_api_helpers import _norm
from bdo_models import PazEntry
from bdo_preview import PreviewHandler, handler_key
from gc_pause import gc_paused
from paz.na_copy import plain_name

from .client_region import client_region
from .coverage_indexes import SourceTables, empty_indexes
from .coverage_report import CoverageReport, FileResult
from .coverage_targets import UnhandledTable
from .errors import describe_error, incomplete_read_error

# (entry, handler) -> the file's bytes and its companions.
ReadFile = Callable[[PazEntry, PreviewHandler], tuple[bytes, dict[str, bytes]]]
Target = tuple[PazEntry, PreviewHandler]


class RunWatcher(Protocol):
    """Told about every file of a run. Files are counted from 1."""

    def start_file(self, number: int, entry: PazEntry) -> None: ...

    def finish_file(self, number: int) -> None: ...


class RunCancelled(Exception):
    """Raised by a `RunWatcher` to end the run without a report."""


def check_file(read: ReadFile, entry: PazEntry, handler: PreviewHandler) -> FileResult:
    """Parse one file as the GUI table does, past the parsed table cache.

    Any exception, from reading or parsing, is that file's result, so one
    broken table does not end the run. What the handler keeps of the file is
    dropped afterwards, so a run over thousands of tables holds only one.
    """
    started = time.perf_counter()
    path = Path(entry.internal_path)
    key = handler_key(path.name, path.suffix)

    def failed(problem: str) -> FileResult:
        return FileResult(entry.internal_path, key, False, None, problem, _elapsed(started))

    try:
        data, companions = read(entry, handler)
    except Exception as ex:  # a read failure is the file's result too
        return failed(describe_error(ex))
    try:
        with gc_paused():
            records = handler.get_records(data, entry, companions)
    except Exception as ex:  # every handler failure is reported, none stops the run
        return failed(describe_error(ex))
    finally:
        handler.release_data(data)
    problem = incomplete_read_error(records)
    if problem is not None:
        return failed(problem)
    return FileResult(entry.internal_path, key, True, len(records), None, _elapsed(started))


def check_files(read: ReadFile, targets: Sequence[Target], watcher: RunWatcher) -> list[FileResult]:
    results: list[FileResult] = []
    for number, (entry, handler) in enumerate(targets, start=1):
        watcher.start_file(number, entry)
        results.append(check_file(read, entry, handler))
        watcher.finish_file(number)
    return results


def build_report(
    paz_root: Path,
    client_version: int | None,
    has_table: Callable[[str], bool],
    results: list[FileResult],
    unhandled: list[UnhandledTable],
    pattern: str | None,
) -> CoverageReport:
    """The report over the loaded folder `paz_root`, with its empty lookup indexes."""
    failed = frozenset(plain_name(_norm(result.file)) for result in results if not result.ok)
    return CoverageReport(
        client_version=client_version,
        region=client_region(paz_root),
        results=results,
        unhandled=unhandled,
        empty_indexes=empty_indexes(SourceTables(has_table, failed), pattern),
    )


def _elapsed(started: float) -> float:
    return round(time.perf_counter() - started, 3)
