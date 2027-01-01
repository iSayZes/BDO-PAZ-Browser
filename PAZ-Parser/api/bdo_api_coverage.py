"""The coverage report from the Settings: which tables of the loaded client do not read, as a text file.

For a user who does not use the command line and is asked for a report. It is
`browser.py --coverage "*bss"` (`cli/coverage_run.py`) with the app's versions
on top, saved next to `app.log`.
"""

from __future__ import annotations

import json
import logging
import threading
from collections.abc import Callable
from datetime import datetime

from app_dirs import log_file
from app_log import app_version_text, logged_error, without_home_folder
from bdo_models import PazEntry
from cli.coverage_report import CoverageReport, summary_line, text_sections
from cli.coverage_run import RunCancelled, build_report, check_files
from cli.coverage_targets import coverage_targets, matching_entries, unhandled_tables
from ui_text import ui_text
from updates.handler_packs import active_pack

from .bdo_api_caches import CacheMixin
from .bdo_api_log import LogMixin
from .bdo_api_renamed_tables import RenamedTablesMixin

REPORT_FILE = "coverage-report.txt"
# Every game table, `.bss` and `.dbss`. The other files with a parsed view take minutes more.
TABLE_PATTERN = "*bss"
# The page hears about the progress every this many tables.
_PROGRESS_EVERY = 20


class _PageProgress:
    """Passes the progress on to the page, and ends the run once `is_over()`."""

    def __init__(self, total: int, is_over: Callable[[], bool], report: Callable[[int, int], None]) -> None:
        self._total = total
        self._is_over = is_over
        self._report = report

    def start_file(self, number: int, entry: PazEntry) -> None:
        if self._is_over():
            raise RunCancelled
        if number % _PROGRESS_EVERY == 1:
            self._report(number - 1, self._total)

    def finish_file(self, number: int) -> None:
        """Nothing to do: the next file reports it."""


class CoverageMixin(CacheMixin, LogMixin, RenamedTablesMixin):
    """Create report in the Settings. One report runs at a time."""

    _coverage_lock = threading.Lock()
    _coverage_stop: threading.Event | None = None

    def start_coverage_report(self) -> dict:
        """Check every table in the background; `app.onCoverageDone` gets the result."""
        if self._paz_root is None:
            return {"ok": False, "error": ui_text("errors.noFolderLoaded")}
        with self._coverage_lock:
            if self._coverage_stop is None:
                self._coverage_stop = threading.Event()
                args = (self._coverage_stop,)
                threading.Thread(target=self._run_coverage, args=args, name="coverage-report", daemon=True).start()
        return {"ok": True}

    def cancel_coverage_report(self) -> None:
        """End the running report after the table it is on."""
        with self._coverage_lock:
            if self._coverage_stop is not None:
                self._coverage_stop.set()

    def _run_coverage(self, stop: threading.Event) -> None:
        try:
            result = self._save_coverage_report(stop)
        except RunCancelled:
            result = {"ok": False, "cancelled": True}
        except Exception as ex:
            result = {"ok": False, "error": logged_error("Could not create the coverage report", ex)}
        finally:
            with self._coverage_lock:
                self._coverage_stop = None
        self._push_js(f"app.onCoverageDone({json.dumps(result)})")

    def _save_coverage_report(self, stop: threading.Event) -> dict:
        self._wait_for_folder_text()
        with self._busy():
            report = self._check_tables(stop)
        path = log_file().with_name(REPORT_FILE)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(without_home_folder(self._report_text(report)), encoding="utf-8")
        logging.info("Coverage report: %s", summary_line(report, TABLE_PATTERN))
        shown = self._show_in_explorer(path)
        # The report is saved either way; the page shows where when Explorer did not open.
        return {"ok": True, "path": str(path), "error": shown.get("error")}

    def _check_tables(self, stop: threading.Event) -> CoverageReport:
        loaded, paz_root, client = self._entries, self._paz_root, self._meta_version
        assert paz_root is not None  # checked before the run started
        entries = matching_entries(loaded, TABLE_PATTERN)
        targets = coverage_targets(entries)

        def is_over() -> bool:
            # Another folder replaced the entries, and its tables would be read with these paths.
            return stop.is_set() or self._entries is not loaded

        watcher = _PageProgress(len(targets), is_over, self._push_coverage_progress)
        results = check_files(lambda entry, handler: self._read_table(handler, entry), targets, watcher)
        return build_report(paz_root, client, self.has_table_file, results, unhandled_tables(entries), TABLE_PATTERN)

    def _push_coverage_progress(self, done: int, total: int) -> None:
        self._push_js(f"app.onCoverageProgress({done}, {total})")

    def _report_text(self, report: CoverageReport) -> str:
        read_as = self._table_client
        client = f"{report.client_version}" + (f" (tables read as {read_as})" if read_as != report.client_version else "")
        head = [
            summary_line(report, TABLE_PATTERN),
            "",
            f"Created:   {datetime.now():%Y-%m-%d %H:%M}",
            f"App:       {app_version_text()}",
            f"Handlers:  {active_pack().version or 'from source'}",
            f"Client:    {client}",
            f"Region:    {report.region or 'unknown'}",
        ]
        return "\n\n".join(["\n".join(head), *text_sections(report)]).rstrip() + "\n"
