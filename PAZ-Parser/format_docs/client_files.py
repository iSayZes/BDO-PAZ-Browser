"""docs/client-files.json: per client, the `.bss` / `.dbss` tables it ships and each doc's known and unknown bytes.

The doc check writes it and the wiki's index page reads it. Versions keep a
layout's bytes from the newest client only; this file has every client's own.

    clients  every client in the file, newest first: the axis of the runs below
    tables   per table, counts over the axis: clients that ship it, clients that do not, and so on in turn
    docs     per doc, `[count, known, unknown]` for clients in a row with the same bytes, `[count]` for clients without any
"""
from __future__ import annotations

import json
import re
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field, replace
from itertools import groupby
from pathlib import Path

from paz.na_copy import plain_name

TABLE_EXTENSIONS = (".bss", ".dbss")
# Files named by two numbers are one format: `553_364.bss`, `11001_0_detail_dialog.bss`.
_NUMBERED = re.compile(r"^\d+_\d+(?=\D)")
_NUMBERED_KEY = "x_y"


@dataclass(frozen=True)
class DocBytes:
    """The bytes of a doc's files on one client, every instance of every field counted.

    Files that fit no layout of the doc have no known bytes.
    """

    known: int
    unknown: int


@dataclass(frozen=True)
class ClientFiles:
    tables: Mapping[int, frozenset[str]] = field(default_factory=dict)
    docs: Mapping[str, Mapping[int, DocBytes]] = field(default_factory=dict)

    @property
    def clients(self) -> tuple[int, ...]:
        """Every client in the file, newest first."""
        measured = (client for sizes in self.docs.values() for client in sizes)
        return tuple(sorted({*self.tables, *measured}, reverse=True))

    def doc_bytes(self, doc: str, client: int) -> DocBytes | None:
        return self.docs.get(doc, {}).get(client)

    def with_tables(self, client: int, tables: frozenset[str]) -> ClientFiles:
        return replace(self, tables={**self.tables, client: tables})

    def with_doc_bytes(self, doc: str, measured: Mapping[int, DocBytes | None]) -> ClientFiles:
        """The file with `measured` for `doc`; None takes a client's bytes out."""
        merged = {**self.docs.get(doc, {}), **measured}
        return replace(self, docs={**self.docs, doc: {client: size for client, size in merged.items() if size is not None}})


def table_key(name: str) -> str:
    """The format a table's file name stands for: `x_y.bss` for a grid cell, an NA copy's plain name, else the name."""
    return _NUMBERED.sub(_NUMBERED_KEY, plain_name(name.rsplit("/", 1)[-1].lower()))


def table_keys(names: Iterable[str]) -> frozenset[str]:
    """The formats of the `.bss` and `.dbss` files among `names`."""
    return frozenset(table_key(name) for name in names if name.lower().endswith(TABLE_EXTENSIONS))


def read_client_files(path: Path) -> ClientFiles:
    """The file at `path`; empty when there is none."""
    if not path.is_file():
        return ClientFiles()
    data = json.loads(path.read_text(encoding="utf-8"))
    axis: list[int] = data["clients"]
    tables: dict[int, set[str]] = {}
    for name, counts in data["tables"].items():
        for client in _present(axis, counts):
            tables.setdefault(client, set()).add(name)
    docs = {doc: _read_sizes(axis, runs) for doc, runs in data["docs"].items()}
    return ClientFiles({client: frozenset(names) for client, names in tables.items()}, docs)


def write_client_files(path: Path, files: ClientFiles) -> bool:
    """Writes `files` to `path`, one line per table and per doc; False when `path` holds the same."""
    axis = files.clients
    names = sorted(set().union(*files.tables.values()))
    tables = {name: _counts([name in files.tables.get(client, ()) for client in axis]) for name in names}
    docs = {doc: size_runs(axis, sizes) for doc, sizes in sorted(files.docs.items()) if sizes}
    text = f'{{\n"clients": {json.dumps(axis)},\n"tables": {_lines(tables)},\n"docs": {_lines(docs)}\n}}\n'
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return False
    path.write_text(text, encoding="utf-8", newline="\n")
    return True


def size_runs(axis: Sequence[int], sizes: Mapping[int, DocBytes]) -> list[list[int]]:
    """`[count, known, unknown]` for each run of clients on `axis` with the same bytes, `[count]` for those without."""
    runs: list[list[int]] = []
    for size, clients in groupby(axis, key=sizes.get):
        count = sum(1 for _ in clients)
        runs.append([count] if size is None else [count, size.known, size.unknown])
    return runs


def _read_sizes(axis: Sequence[int], runs: Iterable[Sequence[int]]) -> dict[int, DocBytes]:
    sizes: dict[int, DocBytes] = {}
    start = 0
    for count, *size in runs:
        if size:
            sizes.update({client: DocBytes(*size) for client in axis[start:start + count]})
        start += count
    return sizes


def _counts(flags: Iterable[bool]) -> list[int]:
    """How long each run of `flags` is, the first one counting True (0 when `flags` starts with False)."""
    runs = [(flag, sum(1 for _ in run)) for flag, run in groupby(flags)]
    counts = [count for _, count in runs]
    return [0, *counts] if runs and not runs[0][0] else counts


def _present(axis: Sequence[int], counts: Iterable[int]) -> list[int]:
    clients: list[int] = []
    start = 0
    for index, count in enumerate(counts):
        if index % 2 == 0:
            clients.extend(axis[start:start + count])
        start += count
    return clients


def _lines(entries: Mapping[str, object]) -> str:
    rows = ",\n".join(f"{json.dumps(name)}: {json.dumps(value, separators=(',', ':'))}" for name, value in entries.items())
    return f"{{\n{rows}\n}}" if rows else "{}"
