"""The progress lines of `--coverage`: one every 250 files, and one naming the file on slow files."""
from __future__ import annotations

import threading

from bdo_models import PazEntry
from cli.coverage_progress import PROGRESS_EVERY, CoverageProgress, still_working_line

_ENTRY = PazEntry(
    archive_name="pad00001.paz",
    internal_path="character/chart.paac",
    offset=0,
    compressed_size=1,
    uncompressed_size=135_515_156,
    compression_type=0,
    encryption_type=0,
)
_NEVER_QUIET = 3600.0
_TIMEOUT = 10.0


def test_a_line_is_printed_every_250_files() -> None:
    lines: list[str] = []

    with CoverageProgress(600, lines.append, _NEVER_QUIET) as run_progress:
        for number in range(1, 601):
            run_progress.start_file(number, _ENTRY)
            run_progress.finish_file(number)

    assert PROGRESS_EVERY == 250
    assert lines == ["250 of 600 files checked…", "500 of 600 files checked…"]


def test_a_slow_file_is_named_until_it_is_done() -> None:
    lines: list[str] = []
    is_named_twice = threading.Event()

    def write(line: str) -> None:
        lines.append(line)
        if len(lines) == 2:
            is_named_twice.set()

    with CoverageProgress(600, write, quiet_seconds=0.01) as run_progress:
        run_progress.start_file(3, _ENTRY)
        assert is_named_twice.wait(_TIMEOUT)

    assert set(lines) == {still_working_line(3, _ENTRY, 600)}


def test_the_slow_line_holds_the_position_path_and_size() -> None:
    assert still_working_line(15341, _ENTRY, 19592) == (
        "Not stuck, still working: file 15,341 of 19,592, character/chart.paac (135.5 MB)…"
    )
