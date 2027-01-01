"""What every doc's Versions says per client (`clients.js`), for the index page's client picker.

A doc's Clients table becomes runs over the axis, `[count, result]` for each
stretch of clients with the same result: 471 clients take a few runs per doc.
The result is a layout number or one of the codes below. Versions keep a
layout's bytes from the newest client it fits, so each layout carries that
client with its known and unknown bytes. Those bytes can miss an unknown field
whose list is empty on that client, so each layout also says whether it has one.
docs/client-files.json adds each client's own bytes and how many of its tables
have a doc; a client it does not hold falls back to the layout's bytes. Files
that fit no layout have their bytes there only, all of them unknown.
"""
from __future__ import annotations

import json
from collections import Counter
from collections.abc import Iterable, Mapping, Sequence, Set
from itertools import groupby

from format_docs import read_layouts
from format_docs.client_files import TABLE_EXTENSIONS, ClientFiles, size_runs, table_key
from format_docs.doc_index import IndexRows, doc_files
from format_docs.versions import ClientCheck
from paz.table_rename import NEW_EXTENSION, OLD_EXTENSION, has_renamed_tables

from .doc_source import DocSource
from .layout_view import layout_views
from .timeline_html import CLIENT_DATES
from .versions_html import layout_versions

# static/clients.js reads the same codes; a layout number is 1 or higher.
NO_FILE_CODE = 0
NO_LAYOUT_CODE = -1
NOT_CHECKED_CODE = -2
# The page opens on the newest client this share of the docs is checked against.
MOST_DOCS = 0.95


def clients_script(docs: Sequence[DocSource], files: ClientFiles, documented: Set[str]) -> str:
    """`documented` holds the formats a doc covers, by `table_key`."""
    checks = {doc: doc.clients for doc in docs if doc.is_converted}
    checked = {doc: clients for doc, clients in checks.items() if clients}
    axis = sorted({check.client for clients in checked.values() for check in clients}, reverse=True)
    data = {
        "axis": axis,
        "start": start_client(axis, list(checked.values())),
        "years": {str(client): date[:4] for client, date in CLIENT_DATES.items() if client in axis},
        "tables": [table_counts(files.tables.get(client), documented) for client in axis],
        "docs": {
            doc.page: {
                "runs": client_runs(axis, clients),
                "sizes": _sizes(doc),
                "bytes": size_runs(axis, files.docs.get(doc.path.name, {})),
            }
            for doc, clients in checked.items()
        },
    }
    return f"var CLIENTS = {json.dumps(data, separators=(',', ':'))};\n"


def documented_tables(docs: Iterable[DocSource], rows: IndexRows) -> frozenset[str]:
    """The tables a doc covers, by `table_key`: its index rows and the files its layouts name."""
    return frozenset(
        table_key(file)
        for doc in docs
        for file in doc_files(doc.path.name, read_layouts(doc.text, doc.path.parent)[0], rows)
        if file.endswith(TABLE_EXTENSIONS)
    )


def table_counts(tables: Set[str] | None, documented: Set[str]) -> list[list[int]] | None:
    """Per extension how many of a client's tables have a doc, and how many it ships; None for a client not on file."""
    if tables is None:
        return None
    by_extension = ([name for name in tables if name.endswith(extension)] for extension in TABLE_EXTENSIONS)
    covered = documented | _renamed(documented) if _is_renamed_client(tables) else documented
    return [[sum(name in covered for name in names), len(names)] for names in by_extension]


def _is_renamed_client(tables: Set[str]) -> bool:
    """Whether a client with these tables ships the former `.dbss` tables as `.bss`, as client 3569 does."""
    return has_renamed_tables(lambda path: table_key(path) in tables)


def _renamed(documented: Set[str]) -> frozenset[str]:
    """The `.bss` names of the documented `.dbss` tables, since the docs keep the old names."""
    return frozenset(name.removesuffix(OLD_EXTENSION) + NEW_EXTENSION for name in documented if name.endswith(OLD_EXTENSION))


def start_client(axis: Sequence[int], checks: Sequence[Sequence[ClientCheck]]) -> int | None:
    """The newest client nearly every doc is checked against, else the one most docs are; None without a client."""
    if not axis:
        return None
    counts = Counter(check.client for clients in checks for check in clients)
    complete = next((client for client in axis if counts[client] >= MOST_DOCS * len(checks)), None)
    return complete if complete is not None else max(axis, key=lambda client: counts[client])


def client_runs(axis: Sequence[int], clients: Iterable[ClientCheck]) -> list[list[int]]:
    """`[count, result]` for each run of clients on `axis` with the same result."""
    results = {check.client: _code(check) for check in clients}
    codes = (results.get(client, NOT_CHECKED_CODE) for client in axis)
    return [[sum(1 for _ in run), code] for code, run in groupby(codes)]


def _code(check: ClientCheck) -> int:
    if check.layout is not None:
        return check.layout
    return NO_LAYOUT_CODE if check.has_file else NO_FILE_CODE


def _sizes(doc: DocSource) -> Mapping[str, tuple[int, int, int, bool]]:
    """Per layout its known bytes, unknown bytes, the client they were counted on and whether it has an `unknown_*` field."""
    views = {view.number: view for view in layout_views(doc)}
    versions = layout_versions(doc.version_rows, max(views))
    return {
        str(version.layout): (
            version.known, version.unknown, version.checked,
            version.unknown > 0 or views[version.layout].has_unknown_field(row.file for row in version.rows),
        )
        for version in versions
    }
