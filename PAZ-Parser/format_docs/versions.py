"""The `## Versions` section: which clients each layout fits, with sizes and coverage.

The doc check writes it between the two markers. A client widens its
layout's range, and sizes come from the newest client checked: the last client of
a row's range, or for the newest layout the newest Clients row that fits it
(the Sizes table holds no column for it). Rows shrink
only when the Clients table says a client of a row now fits another layout
or none (`current_rows`).
The Clients table lists every client the doc check read, with the layout
the files fit, `No documented layout` when they are there but no layout of
the doc reads them, or `No file` when none of the doc's files is in that
client.

Each Clients row also holds the fingerprint of the layouts it was read against
(`fingerprint.py`); the doc check skips a client whose row holds the doc's
current one.
"""
from __future__ import annotations

import re
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field, replace

from _common.layout.walk_model import FileFit, LayoutFit

from .markdown import numbered_lines, tables

VERSIONS_BEGIN = "<!-- versions:begin"
VERSIONS_END = "<!-- versions:end -->"
_LEAD = "Sizes and coverage from the newest client of each row. The newest layout is the current one."
_SIZES_HEADER = ("Layout", "Clients", "File", "Bytes", "Records", "Row bytes")
# The Sizes table while it named the newest client in a Checked column; read until every doc is rewritten.
_OLD_SIZES_HEADER = ("Layout", "Clients", "Checked", "File", "Bytes", "Records", "Row bytes")
_COVERAGE_HEADER = ("Layout", "File", "Known", "Unknown")
_CLIENTS_LEAD = "Every client the doc check read, and the layout its files fit."
_CLIENTS_HEADER = ("Client", "Result", "Checked against")
# The Clients table before its rows held a fingerprint; such rows are read as never checked against one.
_OLD_CLIENTS_HEADER = ("Client", "Result")
NO_FILE = "No file"
NO_LAYOUT = "No documented layout"
_LAYOUT_RESULT = re.compile(r"^Layout (?P<layout>\d+)$")
_CLIENTS = re.compile(r"^(?P<first>\d+)(?: to (?P<last>\d+)| and later)?$")
_BYTES = re.compile(r"^(?P<bytes>[\d,]+)(?: B|$)")
_NO_FINGERPRINT = "-"
# A structure walked once (a string table, a header) says nothing about the record count.
_SINGLE = 1


@dataclass(frozen=True)
class VersionRow:
    """One file of one layout, as the last client checked for it saw it."""

    layout: int
    first: int
    checked: int
    file: str
    size: int
    records: str
    row_bytes: str
    known: int
    unknown: int


@dataclass(frozen=True)
class ClientCheck:
    """A client the doc check read: the layout its files fit, or None when none does.

    `has_file` tells the two Nones apart: the files are there but no documented layout reads them, or none is there.
    `fingerprint` is that of the layouts the files were read against, empty for a row from before rows held one; it
    takes no part in comparing two checks.
    """

    client: int
    layout: int | None
    has_file: bool
    fingerprint: str = field(default="", compare=False)

    @property
    def result(self) -> str:
        if self.layout is not None:
            return f"Layout {self.layout}"
        return NO_LAYOUT if self.has_file else NO_FILE


def rows_from_fit(fit: LayoutFit, client: int) -> tuple[VersionRow, ...]:
    return tuple(_row(fit.layout, client, file) for file in fit.files)


def merge_rows(old: Iterable[VersionRow], new: Iterable[VersionRow]) -> tuple[VersionRow, ...]:
    """`old` with `new` added: ranges widen, sizes follow the newest client, no row of `old` is dropped."""
    merged = {(row.layout, row.file): row for row in old}
    for row in new:
        known = merged.get((row.layout, row.file))
        if known is None:
            merged[(row.layout, row.file)] = row
            continue
        first = min(known.first, row.first)
        newest = row if row.checked >= known.checked else known
        merged[(row.layout, row.file)] = replace(newest, first=first, checked=max(known.checked, row.checked))
    return tuple(sorted(merged.values(), key=lambda row: (-row.layout, row.file)))


def current_rows(rows: Iterable[VersionRow], clients: Sequence[ClientCheck]) -> tuple[VersionRow, ...]:
    """`rows` without what a newer check made stale, judged by the Clients table.

    A row whose newest client now fits another layout or none is dropped,
    as its sizes are that client's. A range whose first client does starts at
    the next client that still fits. A client the table does not hold, or one
    with `No file`, leaves a row as it is.
    """
    layouts = {check.client: check.layout for check in clients if check.has_file}

    def moved(client: int, layout: int) -> bool:
        return layouts.get(client, layout) != layout

    kept: list[VersionRow] = []
    for row in rows:
        if moved(row.checked, row.layout):
            continue
        if moved(row.first, row.layout):
            fitting = [client for client, layout in layouts.items() if layout == row.layout and row.first < client <= row.checked]
            row = replace(row, first=min(fitting, default=row.checked))
        kept.append(row)
    return tuple(kept)


def neighbour_layout(check: ClientCheck, alike: Sequence[int], clients: Iterable[ClientCheck]) -> int | None:
    """The layout to write for `check`, whose files the layouts `alike` all read the same way.

    A table with no rows fits every layout that differs only in its rows, so
    it takes the layout of the next newer client, else that of the next older
    one, when that is one of `alike`. An older client counts only when it was
    read against the same layouts, as its number can be from before a renumber.
    """
    if len(alike) < 2:
        return check.layout
    others = [other for other in clients if other.has_file and other.client != check.client]
    newer = min((other for other in others if other.client > check.client), key=lambda other: other.client, default=None)
    older = max((other for other in others if other.client < check.client), key=lambda other: other.client, default=None)
    if newer is not None and newer.layout in alike:
        return newer.layout
    if older is not None and older.layout in alike and older.fingerprint == check.fingerprint:
        return older.layout
    return check.layout


def merge_clients(old: Iterable[ClientCheck], new: Iterable[ClientCheck]) -> tuple[ClientCheck, ...]:
    """`old` with `new` added, newest client first; a client read again takes its new result."""
    merged = {check.client: check for check in old}
    merged.update((check.client, check) for check in new)
    return tuple(sorted(merged.values(), key=lambda check: -check.client))


def read_clients(text: str) -> tuple[ClientCheck, ...]:
    """The Clients table of a doc's Versions section, newest client first."""
    block = _block(text)
    if block is None:
        return ()
    headers = (_CLIENTS_HEADER, _OLD_CLIENTS_HEADER)
    table = next((table for table in tables(numbered_lines(block)) if table.header in headers), None)
    if table is None:
        return ()
    checks: list[ClientCheck] = []
    for _, cells in table.rows:
        if not _is_row(cells, table.header):
            continue
        client, result, *rest = cells
        fingerprint = rest[0].strip("`") if rest and rest[0] != _NO_FINGERPRINT else ""
        match = _LAYOUT_RESULT.match(result)
        if match:
            checks.append(ClientCheck(int(client), int(match.group("layout")), True, fingerprint))
        elif result in (NO_FILE, NO_LAYOUT):
            checks.append(ClientCheck(int(client), None, result == NO_LAYOUT, fingerprint))
    return merge_clients((), checks)


def read_rows(text: str) -> tuple[VersionRow, ...]:
    """The rows the Versions section of a doc holds now."""
    block = _block(text)
    if block is None:
        return ()
    found = tables(numbered_lines(block))
    sizes = next((table for table in found if table.header in (_SIZES_HEADER, _OLD_SIZES_HEADER)), None)
    coverage = next((table for table in found if table.header == _COVERAGE_HEADER), None)
    if sizes is None or coverage is None:
        return ()
    covered = {
        (int(cells[0]), cells[1].strip("`")): (_bytes(cells[2]), _bytes(cells[3]))
        for _, cells in coverage.rows
        if _is_row(cells, _COVERAGE_HEADER)
    }
    clients = read_clients(text)
    rows: list[VersionRow] = []
    for _, cells in sizes.rows:
        if not _is_row(cells, sizes.header):
            continue
        if sizes.header == _OLD_SIZES_HEADER:
            layout, clients_cell, checked_cell, file, size, records, row_bytes = cells
        else:
            layout, clients_cell, file, size, records, row_bytes = cells
            checked_cell = ""
        match = _CLIENTS.match(clients_cell)
        if not match:
            continue
        first = int(match.group("first"))
        checked = int(checked_cell) if checked_cell.isdigit() else _newest_client(match, int(layout), first, clients)
        name = file.strip("`")
        known, unknown = covered.get((int(layout), name), (0, 0))
        rows.append(VersionRow(int(layout), first, checked, name, _bytes(size), records, row_bytes, known, unknown))
    return tuple(rows)


def _newest_client(match: re.Match[str], layout: int, first: int, clients: Sequence[ClientCheck]) -> int:
    """The client a row's sizes come from: its last client, or for `<first> and later` the newest that fits its layout."""
    if match.group("last"):
        return int(match.group("last"))
    if not match.group(0).endswith("later"):
        return first
    return max((check.client for check in clients if check.layout == layout and check.client >= first), default=first)


def write_rows(text: str, rows: Sequence[VersionRow], clients: Sequence[ClientCheck], newest_layout: int) -> str:
    """`text` with the Versions block rewritten from `rows` and `clients`; unchanged when it has no markers."""
    lines = text.splitlines(keepends=True)
    span = marker_span(lines)
    if span is None:
        return text
    begin, end = span
    newline = "\r\n" if lines[begin].endswith("\r\n") else "\n"
    body = render_rows(rows, clients, newest_layout)
    middle = newline + newline.join(body.splitlines()) + newline + newline if body else newline
    return "".join(lines[: begin + 1]) + middle + "".join(lines[end:])


def render_rows(rows: Sequence[VersionRow], clients: Sequence[ClientCheck], newest_layout: int) -> str:
    parts: list[str] = []
    if rows:
        parts.append(_sizes_and_coverage(rows, newest_layout))
    if clients:
        results = [(str(check.client), check.result, _fingerprint_cell(check)) for check in clients]
        parts.append(f"{_CLIENTS_LEAD}\n\n{_table(_CLIENTS_HEADER, results)}")
    return "\n\n".join(parts)


def _sizes_and_coverage(rows: Sequence[VersionRow], newest_layout: int) -> str:
    sizes = [
        (str(row.layout), clients_text(row, newest_layout), f"`{row.file}`", f"{row.size:,}", row.records, row.row_bytes)
        for row in rows
    ]
    coverage = [
        (str(row.layout), f"`{row.file}`", _share(row.known, row.size), _share(row.unknown, row.size))
        for row in rows
    ]
    return f"{_LEAD}\n\n{_table(_SIZES_HEADER, sizes)}\n\n{_table(_COVERAGE_HEADER, coverage)}"


def _row(layout: int, client: int, file: FileFit) -> VersionRow:
    repeated = {name: stats for name, stats in file.rows.items() if stats.count > _SINGLE} or file.rows
    records = ", ".join(f"{stats.count:,} {name}" for name, stats in repeated.items())
    main = max(repeated.values(), key=lambda stats: stats.count, default=None)
    if main is None:
        row_bytes = "-"
    elif main.smallest == main.largest:
        row_bytes = f"{main.smallest:,}"
    else:
        row_bytes = f"{main.smallest:,} to {main.largest:,}, {round(main.average):,} on average"
    return VersionRow(layout, client, client, file.file, file.size, records or "-", row_bytes, file.known, file.unknown)


def without_fingerprints(markdown: str) -> str:
    """`markdown` with the Checked against column left out of its Clients table, for readers who only want the results."""
    lines: list[str] = []
    in_clients = False
    for line in markdown.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")] if line.lstrip().startswith("|") else []
        if tuple(cells) == _CLIENTS_HEADER:
            in_clients = True
        elif not cells:
            in_clients = False
        lines.append(_table_line(cells[:-1]) if in_clients else line)
    return "\n".join(lines)


def _table_line(cells: Sequence[str]) -> str:
    return "| " + " | ".join(cells) + " |"


def _fingerprint_cell(check: ClientCheck) -> str:
    return f"`{check.fingerprint}`" if check.fingerprint else _NO_FINGERPRINT


def clients_text(row: VersionRow, newest_layout: int) -> str:
    """`3464 and later` for the newest layout, `3401 to 3458` or one client for an older one."""
    if row.layout == newest_layout:
        return f"{row.first} and later"
    return str(row.first) if row.first == row.checked else f"{row.first} to {row.checked}"


def _share(part: int, whole: int) -> str:
    percent = 100 * part / whole if whole else 0.0
    return f"{part:,} B ({percent:.1f}%)"


def _bytes(cell: str) -> int:
    match = _BYTES.match(cell.strip())
    return int(match.group("bytes").replace(",", "")) if match else 0


def _is_row(cells: Sequence[str], header: Sequence[str]) -> bool:
    """A table row the reader can use: one cell per column and a Layout number, so hand edits do not crash it."""
    return len(cells) == len(header) and cells[0].isdigit()


def _table(header: Sequence[str], rows: Sequence[Sequence[str]]) -> str:
    widths = [max(len(cell) for cell in column) for column in zip(header, *rows)]
    lines = [header, tuple("-" * width for width in widths), *rows]
    return "\n".join("| " + " | ".join(cell.ljust(width) for cell, width in zip(line, widths)) + " |" for line in lines)


def marker_span(lines: Sequence[str]) -> tuple[int, int] | None:
    """The indexes of the `versions:begin` and `versions:end` lines, or None unless both are there in that order."""
    begin = next((index for index, line in enumerate(lines) if line.strip().startswith(VERSIONS_BEGIN)), None)
    end = next((index for index, line in enumerate(lines) if line.strip() == VERSIONS_END), None)
    if begin is None or end is None or end < begin:
        return None
    return begin, end


def _block(text: str) -> str | None:
    lines = text.splitlines()
    span = marker_span(lines)
    return None if span is None else "\n".join(lines[span[0] + 1 : span[1]])
