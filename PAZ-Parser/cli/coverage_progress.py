"""The progress lines of `--coverage`, on stderr."""
from __future__ import annotations

import threading
import time
from collections.abc import Callable
from types import TracebackType

from bdo_models import PazEntry

from .stdio import progress

# A progress line every this many files.
PROGRESS_EVERY = 250
# After this many seconds without a line, one names the file being read.
QUIET_SECONDS = 10.0

_BYTES_PER_MB = 1_000_000


class CoverageProgress:
    """Prints how far a run is, and the current file when the files are slow.

    The class action charts take seconds each, so 250 files can take minutes.
    A thread watches for that, since the run is inside a handler meanwhile.
    """

    def __init__(
        self, total: int, write: Callable[[str], None] = progress, quiet_seconds: float = QUIET_SECONDS
    ) -> None:
        self._total = total
        self._write = write
        self._quiet_seconds = quiet_seconds
        self._current: tuple[int, PazEntry] | None = None
        self._last_line = time.monotonic()
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._watcher = threading.Thread(target=self._watch, name="coverage-progress", daemon=True)

    def __enter__(self) -> CoverageProgress:
        self._watcher.start()
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, traceback: TracebackType | None
    ) -> None:
        self._stop.set()
        self._watcher.join()

    def start_file(self, number: int, entry: PazEntry) -> None:
        """File `number`, counted from 1, is about to be read."""
        self._current = (number, entry)

    def finish_file(self, number: int) -> None:
        if number % PROGRESS_EVERY == 0:
            self._print(f"{number:,} of {self._total:,} files checked…")

    def _print(self, line: str) -> None:
        with self._lock:
            self._write(line)
            self._last_line = time.monotonic()

    def _watch(self) -> None:
        wait = self._quiet_seconds
        while not self._stop.wait(wait):
            quiet = time.monotonic() - self._last_line
            if quiet >= self._quiet_seconds and self._current is not None:
                self._print(still_working_line(*self._current, self._total))
                quiet = 0.0
            wait = max(self._quiet_seconds - quiet, 0.0)


def still_working_line(number: int, entry: PazEntry, total: int) -> str:
    size = entry.uncompressed_size / _BYTES_PER_MB
    return f"Not stuck, still working: file {number:,} of {total:,}, {entry.internal_path} ({size:,.1f} MB)…"
