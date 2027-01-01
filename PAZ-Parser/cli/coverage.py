"""`browser.py --coverage`: parse every file that has a parsed view and report what does not read.

A table fails when its layout differs from the one its handler reads. A table
without a handler is reported too, since a patch that renames tables makes
them open as raw hex without a single failure. The reports of two clients can
be diffed.
"""
from __future__ import annotations

import argparse
import time
from collections.abc import Callable
from pathlib import Path

from api.bdo_api import Api
from api.bdo_api_helpers import _norm
from bdo_models import PazEntry
from bdo_preview import PreviewHandler, handler_key
from paz.na_copy import plain_name

from .client_region import client_region
from .coverage_indexes import SourceTables, empty_indexes
from .coverage_progress import CoverageProgress
from .coverage_report import CoverageReport, FileResult, summary_line, write_report
from .coverage_targets import coverage_targets, matching_entries, unhandled_tables
from .errors import CliError, describe_error, incomplete_read_error
from .records import output_format
from .session import open_session, resolve_paz_root
from .stdio import error, progress

# (entry, handler) -> the file's bytes and its companions.
ReadFile = Callable[[PazEntry, PreviewHandler], tuple[bytes, dict[str, bytes]]]


def check_file(read: ReadFile, entry: PazEntry, handler: PreviewHandler) -> FileResult:
    """Parse one file as the GUI table does.

    Any exception, from reading or parsing, is that file's result, so one
    broken table does not end the run. The handler's cached parse is dropped
    afterwards, so a run over thousands of tables keeps only one in memory.
    """
    started = time.perf_counter()
    path = Path(entry.internal_path)
    key = handler_key(path.name, path.suffix)
    try:
        data, companions = read(entry, handler)
    except Exception as ex:  # a read failure is the file's result too
        return FileResult(entry.internal_path, key, False, None, describe_error(ex), _elapsed(started))
    try:
        records = handler.all_records(data, entry, companions)
    except Exception as ex:  # every handler failure is reported, none stops the run
        return FileResult(entry.internal_path, key, False, None, describe_error(ex), _elapsed(started))
    finally:
        handler.release_data(data)
    problem = incomplete_read_error(records)
    if problem is not None:
        return FileResult(entry.internal_path, key, False, None, problem, _elapsed(started))
    return FileResult(entry.internal_path, key, True, len(records), None, _elapsed(started))


def check_files(read: ReadFile, targets: list[tuple[PazEntry, PreviewHandler]]) -> list[FileResult]:
    results: list[FileResult] = []
    with CoverageProgress(len(targets)) as run_progress:
        for number, (entry, handler) in enumerate(targets, start=1):
            run_progress.start_file(number, entry)
            results.append(check_file(read, entry, handler))
            run_progress.finish_file(number)
    return results


def run_coverage(args: argparse.Namespace) -> int:
    output = output_format(args)
    pattern = args.coverage or None
    try:
        paz_root = resolve_paz_root(args.paz_folder)
        # The indexes add 7 s to a first run over the tables of client 3561 (37 s), 0.1 s from their cache.
        api = open_session(str(paz_root), load_loc=False)
    except CliError as ex:
        error(str(ex))
        return 1

    entries = matching_entries(api.entries, pattern)
    targets = coverage_targets(entries)
    unhandled = unhandled_tables(entries)
    if not targets and not unhandled:
        error(f"no table or file with a parsed view matches '{pattern}'." if pattern else "no file has a parsed view.")
        return 1
    progress(f"Parsing {len(targets):,} files…")
    results = check_files(_reader(api), targets)
    report = CoverageReport(
        client_version=api.meta_version,
        region=client_region(paz_root),
        results=results,
        unhandled=unhandled,
        empty_indexes=empty_indexes(_source_tables(api, results), pattern),
    )
    write_report(report, output)
    progress(summary_line(report, pattern))
    return 0


def _reader(api: Api) -> ReadFile:
    def read(entry: PazEntry, handler: PreviewHandler) -> tuple[bytes, dict[str, bytes]]:
        return api.read_entry(entry.internal_path), api.entry_companions(handler, entry)

    return read


def _source_tables(api: Api, results: list[FileResult]) -> SourceTables:
    failed = frozenset(plain_name(_norm(result.file)) for result in results if not result.ok)
    return SourceTables(api.has_table_file, failed)


def _elapsed(started: float) -> float:
    return round(time.perf_counter() - started, 3)
