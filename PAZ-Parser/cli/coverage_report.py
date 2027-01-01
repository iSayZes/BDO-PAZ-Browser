"""What a `--coverage` run found, as JSON, CSV, text and one closing line."""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import asdict, dataclass, field

from .coverage_indexes import EmptyCause, EmptyIndex
from .coverage_targets import UnhandledTable
from .record_output import OutputFormat, format_json, format_table, write_records
from .stdio import write_raw

# The text output lists this many tables without a handler. Client 1000 has
# 25,385, nearly all of them one file per NPC dialog.
MAX_UNHANDLED_ROWS = 500

_NO_HANDLER_ERROR = "no handler, opens as raw hex"
_CAUSE_TEXT = {
    EmptyCause.RENAMED_TABLE: "the client has it under the other extension",
    EmptyCause.UNREADABLE_TABLE: "the client has it, but it could not be read",
    EmptyCause.MISSING_OFFSET_TABLE: "missing, but the client has its table",
    EmptyCause.MISSING_TABLE: "not in this client",
    EmptyCause.NO_ENTRIES: "parses, nothing in it for this index",
}


@dataclass(frozen=True)
class FileResult:
    """One file's outcome: `records` when it parsed, `error` when it did not."""

    file: str
    handler: str | None
    ok: bool
    records: int | None
    error: str | None
    seconds: float


@dataclass(frozen=True)
class CoverageReport:
    """One run: the parsed files, the tables without a handler and the empty indexes."""

    client_version: int | None
    region: str | None
    results: list[FileResult]
    unhandled: list[UnhandledTable] = field(default_factory=list)
    empty_indexes: list[EmptyIndex] = field(default_factory=list)

    @property
    def failures(self) -> list[FileResult]:
        return [result for result in self.results if not result.ok]

    @property
    def renamed(self) -> list[UnhandledTable]:
        """The unhandled tables with a handler under their other extension."""
        return [table for table in self.unhandled if table.handler_exists_for is not None]

    @property
    def broken_indexes(self) -> list[EmptyIndex]:
        return [index for index in self.empty_indexes if index.is_fault]

    @property
    def harmless_indexes(self) -> list[EmptyIndex]:
        """The empty indexes a client that reads without errors can have too."""
        return [index for index in self.empty_indexes if not index.is_fault]


def coverage_document(report: CoverageReport) -> dict:
    """The `--coverage --json` document.

    `files`, `passed`, `failed` and `results` count and list only the files a
    handler parses, as they did before the report had `unhandled`.
    """
    return {
        "client_version": report.client_version,
        "region": report.region,
        "files": len(report.results),
        "passed": len(report.results) - len(report.failures),
        "failed": len(report.failures),
        "no_handler": len(report.unhandled),
        "renamed": len(report.renamed),
        "broken_indexes": len(report.broken_indexes),
        "unhandled": [asdict(table) for table in report.unhandled],
        "empty_indexes": [
            {"kind": index.kind, "is_fault": index.is_fault, "cause": index.cause.value, "tables": list(index.tables)}
            for index in report.empty_indexes
        ],
        "results": [asdict(result) for result in report.results],
    }


def csv_rows(report: CoverageReport) -> list[dict]:
    """One row per parsed file, then one per table without a handler, told apart by `status`."""
    parsed = [
        {**asdict(result), "status": "passed" if result.ok else "failed", "handler_exists_for": None}
        for result in report.results
    ]
    unhandled = [
        {
            **asdict(FileResult(table.file, None, False, None, _NO_HANDLER_ERROR, 0.0)),
            "status": "no_handler",
            "handler_exists_for": table.handler_exists_for,
        }
        for table in report.unhandled
    ]
    return [*parsed, *unhandled]


def summary_line(report: CoverageReport, pattern: str | None = None) -> str:
    """The run's last line. It starts with `OK` only when every file and index of the run reads."""
    client = f"client {report.client_version}" + (f", files matching '{pattern}'" if pattern else "")
    total = len(report.results) + len(report.unhandled)
    passed = len(report.results) - len(report.failures)
    problems = _problems(report)
    verdict = "NOT OK" if problems else "OK"
    parts = [f"{passed:,} of {total:,} files parse", *problems]
    if report.harmless_indexes:
        parts.append(f"{len(report.harmless_indexes):,} lookup indexes empty without an error")
    return f"{verdict} ({client}): {', '.join(parts)}."


def _problems(report: CoverageReport) -> list[str]:
    problems: list[str] = []
    if report.failures:
        problems.append(f"{len(report.failures):,} failed to parse")
    if report.unhandled:
        renamed = f" ({len(report.renamed):,} look renamed)" if report.renamed else ""
        problems.append(f"{len(report.unhandled):,} without a handler{renamed}")
    if report.broken_indexes:
        problems.append(f"{len(report.broken_indexes):,} lookup indexes not built")
    return problems


def text_sections(report: CoverageReport) -> list[str]:
    """One titled table per kind of finding, none for a client without any."""
    failures = [{"file": r.file, "handler": r.handler, "error": r.error} for r in report.failures]
    # Renames first, so the row limit never hides one behind tables nobody has documented.
    unhandled = sorted(report.unhandled, key=lambda table: table.handler_exists_for is None)
    faults = report.broken_indexes
    harmless = report.harmless_indexes
    sections = [
        _section(f"Failed to parse: {len(failures):,}", format_table(failures, max_width=None)),
        _section(
            f"Without a handler, open as raw hex: {len(unhandled):,}",
            format_table([asdict(table) for table in unhandled[:MAX_UNHANDLED_ROWS]], max_width=None),
            _cut_note(len(unhandled)),
        ),
        _section(f"Lookup indexes not built: {len(faults):,}", _index_table(faults)),
        _section(f"Empty lookup indexes, no error found: {len(harmless):,}", _index_table(harmless)),
    ]
    return [section for section in sections if section]


def _section(title: str, table: str, note: str = "") -> str:
    return f"{title}\n\n{table}{note}" if table else ""


def _cut_note(total: int) -> str:
    hidden = total - MAX_UNHANDLED_ROWS
    return f"… and {hidden:,} more, all of them with --json or --csv\n" if hidden > 0 else ""


def _index_table(indexes: Sequence[EmptyIndex]) -> str:
    rows = [
        {"index": index.kind, "table": ", ".join(index.tables), "cause": _CAUSE_TEXT[index.cause]}
        for index in indexes
    ]
    return format_table(rows, max_width=None)


def write_report(report: CoverageReport, output: OutputFormat) -> None:
    """JSON and CSV hold every file, the text output only the findings. CSV leaves the indexes out."""
    if output is OutputFormat.JSON:
        write_raw(format_json(coverage_document(report)))
    elif output is OutputFormat.CSV:
        write_records(csv_rows(report), output)
    else:
        write_raw("\n".join(text_sections(report)))
