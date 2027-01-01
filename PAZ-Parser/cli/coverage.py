"""`browser.py --coverage`: parse every file that has a parsed view and report what does not read.

A table fails when its layout differs from the one its handler reads. A table
without a handler is reported too, since a patch that renames tables makes
them open as raw hex without a single failure. The reports of two clients can
be diffed.
"""
from __future__ import annotations

import argparse

from api.bdo_api import Api
from bdo_models import PazEntry
from bdo_preview import PreviewHandler

from .coverage_progress import CoverageProgress
from .coverage_report import summary_line, write_report
from .coverage_run import ReadFile, build_report, check_files
from .coverage_targets import coverage_targets, matching_entries, unhandled_tables
from .errors import CliError
from .records import output_format
from .session import open_session, resolve_paz_root
from .stdio import error, progress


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
    with CoverageProgress(len(targets)) as run_progress:
        results = check_files(_reader(api), targets, run_progress)
    report = build_report(paz_root, api.meta_version, api.has_table_file, results, unhandled, pattern)
    write_report(report, output)
    progress(summary_line(report, pattern))
    return 0


def _reader(api: Api) -> ReadFile:
    def read(entry: PazEntry, handler: PreviewHandler) -> tuple[bytes, dict[str, bytes]]:
        return api.read_entry(entry.internal_path), api.entry_companions(handler, entry)

    return read
