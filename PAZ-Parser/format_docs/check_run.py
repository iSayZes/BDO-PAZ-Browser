"""Checks one format doc: the doc rules, then its layouts against a client's game files.

The game files come in through `read_file`, so the check runs the same on a
PAZ folder (check_docs.py) and on bytes a test builds.
"""
from __future__ import annotations

import time
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, replace
from enum import Enum
from pathlib import Path

from paz.table_rename import find_table

from _common.layout.model import Layout
from _common.layout.store import layouts_of
from _common.layout.walk_model import LayoutFit, LayoutMiss, Unwalkable

from .doc_checks import check_doc, is_converted, read_layouts
from .client_files import DocBytes
from .doc_index import IndexRows, doc_files
from .fingerprint import layouts_fingerprint
from .fit import fit_layout, fit_layouts
from .new_layout import is_only_newest_untried, layouts_read_alike, reads_a_change
from .versions import (
    ClientCheck,
    VersionRow,
    current_rows,
    merge_clients,
    merge_rows,
    neighbour_layout,
    read_clients,
    read_rows,
    rows_from_fit,
    write_rows,
)

FileReader = Callable[[str], "bytes | None"]
# Another program (a virus scanner, an editor) can hold a doc for a moment; wait for it this long at most.
_WRITE_ATTEMPTS = 40
_WRITE_WAIT_SECONDS = 0.25


class UnreadableFile(Exception):
    """Raised by a `FileReader` that cannot pick or read a file, e.g. two PAZ paths share its name."""


class Status(Enum):
    OK = "ok"
    UPDATED = "Versions updated"
    PROBLEMS = "doc problems"
    NO_FIT = "fits no layout"
    TWO_FIT = "fits two layouts"
    SKIPPED = "game check skipped"
    NOT_CONVERTED = "skipped (not converted)"
    CHECKED_BEFORE = "checked before"

    @property
    def stops_commit(self) -> bool:
        return self in (Status.UPDATED, Status.PROBLEMS, Status.NO_FIT, Status.TWO_FIT)


@dataclass(frozen=True)
class VersionsUpdate:
    """What one client adds to a doc's Versions: its Clients row and the size rows of the layout it fits."""

    newest_layout: int
    check: ClientCheck
    rows: tuple[VersionRow, ...] = ()
    # Every layout that reads the client's files the same way, newest first; more than one for tables with no rows.
    alike: tuple[int, ...] = ()
    # The doc's game files; rows of any other file are dropped. Empty when the caller does not know them.
    files: tuple[str, ...] = ()

    @property
    def doc_bytes(self) -> DocBytes | None:
        """The doc's bytes on this client; None when the check did not walk its files to the end."""
        if not self.rows:
            return None
        return DocBytes(sum(row.known for row in self.rows), sum(row.unknown for row in self.rows))

    def apply(self, text: str) -> str:
        """`text` with this update merged into its Versions section."""
        return apply_updates(text, (self,))


def apply_updates(text: str, updates: Sequence[VersionsUpdate]) -> str:
    """`text` with `updates` merged into its Versions section in order, parsed and written once."""
    if not updates:
        return text
    clients = read_clients(text)
    new_rows: list[VersionRow] = []
    for update in updates:
        layout = neighbour_layout(update.check, update.alike, clients)
        clients = merge_clients(clients, (replace(update.check, layout=layout),))
        new_rows.extend(replace(row, layout=layout) if layout is not None else row for row in update.rows)
    rows = merge_rows(current_rows(read_rows(text), clients), new_rows)
    files = updates[-1].files
    if files:
        rows = tuple(row for row in rows if row.file in files)
    return write_rows(text, rows, clients, updates[-1].newest_layout)


@dataclass(frozen=True)
class DocOutcome:
    """A doc's check; `update` is the Versions change when the caller merges and writes it (`defer_write`).

    `measured` is the doc's bytes on the client, for docs/client-files.json; None when the check did not count them.
    """

    doc: Path
    status: Status
    messages: tuple[str, ...] = ()
    update: VersionsUpdate | None = None
    measured: DocBytes | None = None


@dataclass(frozen=True)
class Client:
    """The client whose files `read_file` returns, by the number Versions names it with."""

    number: int
    read_file: FileReader
    # Whether the client's `.meta` lists a file, also when its archive is not on disk; None when there is no `.meta` to ask.
    lists_file: Callable[[str], bool] | None = None

    def read_doc_file(self, name: str) -> bytes | None:
        """`name`, else the other name the client ships a table by: its NA copy or its renamed file.

        The rules live in `paz/na_copy.py` and `paz/table_rename.py`, which the browser's lookups share.
        """
        return find_table(self.read_file, name, _has_own_doc)

    def has_doc_file(self, name: str) -> bool:
        """True when the client has `name`, its NA copy or its renamed file, whether or not its archive is on disk."""
        lists_file = self.lists_file
        if lists_file is None:
            return False
        return find_table(lambda wanted: lists_file(wanted) or None, name, _has_own_doc) is not None


def _has_own_doc(name: str) -> bool:
    return layouts_of(name.rsplit("/", 1)[-1]) is not None


def check_doc_file(
    path: Path, rows: IndexRows, client: Client | None, *, write: bool = True, recheck: bool = False, defer_write: bool = False
) -> DocOutcome:
    """Check `path`; with a client, walk its files and rewrite Versions in place when they change (unless `write` is off).

    A doc not in the layout format yet is skipped: the doc rules do not apply to it. Each client
    goes into the Clients table: the layout its files fit, `No documented layout` when they fit
    none, or `No file` when none of the doc's files is in it, under its name or as its NA copy
    (`Client.read_doc_file`). When none can be read but the client's `.meta` lists one, its archive
    is missing (a pruned test client): that skips the game check. A file the reader cannot pick also
    skips the game check for this doc and client and leaves Versions as they are. A client the
    table already holds, read against the same layouts, is not read again unless `recheck` is set;
    one read against all but the newest layout is read by that one only (`_check_newest`).
    With `defer_write` the change comes back in the outcome instead, for the caller to merge and
    write: a worker process must not rewrite a doc that another worker may be reading as a
    shared layout, and a run over many clients writes each doc once in a while, not per client.
    """
    text = path.read_text(encoding="utf-8")
    if not is_converted(text):
        return DocOutcome(path, Status.NOT_CONVERTED)
    folder = path.parent
    problems = check_doc(text, folder)
    if problems:
        return DocOutcome(path, Status.PROBLEMS, tuple(str(problem) for problem in problems))
    if client is None:
        return DocOutcome(path, Status.OK)
    layouts, _ = read_layouts(text, folder)
    if not layouts:
        return DocOutcome(path, Status.SKIPPED, ("no layout to read its files by",))
    names = doc_files(path.name, layouts, rows)
    fingerprint = layouts_fingerprint(layouts, names)
    stored = None if recheck else next((check for check in read_clients(text) if check.client == client.number), None)
    if stored is not None and stored.fingerprint == fingerprint:
        return DocOutcome(path, Status.CHECKED_BEFORE)
    if stored is not None and not (write and is_only_newest_untried(layouts, names, stored.fingerprint)):
        stored = None
    if stored is not None and not stored.has_file:
        kept = VersionsUpdate(layouts[0].number, replace(stored, fingerprint=fingerprint), files=names)
        return _outcome(path, text, Status.SKIPPED, (), kept, defer_write)
    files: dict[str, bytes] = {}
    missing: list[str] = []
    for name in names:
        try:
            data = client.read_doc_file(name)
        except UnreadableFile as error:
            return DocOutcome(path, Status.SKIPPED, (str(error),))
        if data is None:
            missing.append(name)
        else:
            files[name] = data
    newest = layouts[0].number
    if not files:
        unarchived = [name for name in missing if client.has_doc_file(name)]
        if unarchived:
            return DocOutcome(path, Status.SKIPPED, (f"the archives of its files are not in the PAZ folder ({', '.join(unarchived)})",))
        reason = f"none of its files is in the PAZ folder ({', '.join(missing) or 'no files listed'})"
        if not missing or not write:
            return DocOutcome(path, Status.SKIPPED, (reason,))
        return _outcome(path, text, Status.SKIPPED, (reason,), VersionsUpdate(newest, ClientCheck(client.number, None, False, fingerprint), files=names), defer_write)
    try:
        if stored is not None:
            outcome = _check_newest(path, text, layouts, names, files, replace(stored, fingerprint=fingerprint), defer_write)
            if outcome is not None:
                return outcome
        result = fit_layouts(layouts, files)
    except Unwalkable as reason:
        return DocOutcome(path, Status.SKIPPED, (f"a walk cannot follow it: {reason}",))
    if not isinstance(result, LayoutFit):
        broken = ", ".join(dict.fromkeys(miss.file for miss in result))
        messages = (f"client {client.number} fits no layout of {broken}", *_breaks(result))
        if not write:
            return DocOutcome(path, Status.NO_FIT, messages)
        update = VersionsUpdate(newest, ClientCheck(client.number, None, True, fingerprint), files=names)
        return _outcome(path, text, Status.NO_FIT, messages, update, defer_write, always=Status.NO_FIT)
    notes = tuple(f"not in the PAZ folder: {name}" for name in missing)
    if not write:
        return DocOutcome(path, Status.OK, notes + (f"fits Layout {result.layout}",))
    update = VersionsUpdate(
        newest, ClientCheck(client.number, result.layout, True, fingerprint), rows_from_fit(result, client.number),
        layouts_read_alike(result, layouts), names,
    )
    return _outcome(path, text, Status.OK, notes, update, defer_write)


def check_and_measure(path: Path, rows: IndexRows, client: Client, *, recheck: bool = False, is_measured: bool = False) -> DocOutcome:
    """`check_doc_file` with its write deferred, and the doc's bytes on `client` in the outcome.

    A check that walks the files counts the bytes as it goes. One that keeps an earlier result
    walks them here by that result's layout, unless the bytes are on file already (`is_measured`).
    Files that fit no layout count as unknown from the first byte to the last.
    """
    outcome = check_doc_file(path, rows, client, recheck=recheck, defer_write=True)
    if outcome.update is not None and outcome.update.doc_bytes is not None:
        return replace(outcome, measured=outcome.update.doc_bytes)
    if outcome.status not in (Status.OK, Status.UPDATED, Status.CHECKED_BEFORE, Status.NO_FIT):
        return outcome
    # The bytes on file can be those of a layout that no longer fits.
    is_new_miss = outcome.status is Status.NO_FIT and outcome.update is not None
    if is_measured and not is_new_miss:
        return outcome
    check = outcome.update.check if outcome.update is not None else next(
        (check for check in read_clients(path.read_text(encoding="utf-8")) if check.client == client.number), None
    )
    if check is None or not check.has_file:
        return outcome
    return replace(outcome, measured=measure_doc(path, rows, client, check.layout))


def measure_doc(path: Path, rows: IndexRows, client: Client, layout: int | None) -> DocBytes | None:
    """The known and unknown bytes of `path`'s files on `client`; None when they cannot be read by `layout`.

    With `layout` None the files fit no layout, and all their bytes are unknown.
    """
    layouts, _ = read_layouts(path.read_text(encoding="utf-8"), path.parent)
    try:
        found = {name: client.read_doc_file(name) for name in doc_files(path.name, layouts, rows)}
        files = {name: data for name, data in found.items() if data is not None}
        if layout is None:
            return DocBytes(0, sum(len(data) for data in files.values())) if files else None
        fit = fit_layout(layouts, layout, files)
    except (UnreadableFile, Unwalkable):
        return None
    if not isinstance(fit, LayoutFit) or not fit.files:
        return None
    return DocBytes(sum(file.known for file in fit.files), sum(file.unknown for file in fit.files))


def _check_newest(
    path: Path, text: str, layouts: Sequence[Layout], names: tuple[str, ...], files: Mapping[str, bytes], stored: ClientCheck,
    defer_write: bool,
) -> DocOutcome | None:
    """The check of a client whose `stored` result covers every layout but the newest; None when it is the first to fit.

    The stored result stays when the newest layout breaks, or reads nothing the older one reads another way.
    A client that fits both stops the check: the doc does not tell the two layouts apart.
    """
    newest = layouts[0].number
    result = fit_layouts(layouts[:1], files)
    kept = VersionsUpdate(newest, stored, files=names)
    if not isinstance(result, LayoutFit):
        if stored.layout is not None:
            return _outcome(path, text, Status.OK, (), kept, defer_write)
        messages = (f"client {stored.client} fits no layout, the new one included", *_breaks(result))
        return _outcome(path, text, Status.NO_FIT, messages, kept, defer_write, always=Status.NO_FIT)
    if stored.layout is None:
        return None
    if not reads_a_change(result, layouts):
        return _outcome(path, text, Status.OK, (), kept, defer_write)
    return DocOutcome(path, Status.TWO_FIT, (
        f"client {stored.client} fits Layout {stored.layout} and the new Layout {newest}",
        f"give Layout {newest} a field that holds one value there and another one in the older files, such as `u8 = 1`",
    ))


def _breaks(misses: Sequence[LayoutMiss]) -> tuple[str, ...]:
    return tuple(f"Layout {miss.layout} breaks in {miss.file}: {miss.error}" for miss in misses)


def _outcome(
    path: Path, text: str, unchanged: Status, messages: tuple[str, ...], update: VersionsUpdate, defer_write: bool,
    always: Status | None = None,
) -> DocOutcome:
    """The outcome of `update`: `unchanged` when it changes nothing, else UPDATED (or `always`), written now unless deferred.

    A deferred update that takes its neighbour's layout always goes to the caller: the neighbour's new result may
    still wait there, not yet in `text`.
    """
    updated = update.apply(text)
    if updated == text:
        waits = defer_write and len(update.alike) > 1
        return DocOutcome(path, always or unchanged, messages, update if waits else None)
    if defer_write:
        return DocOutcome(path, always or Status.UPDATED, messages, update)
    write_doc(path, updated)
    return DocOutcome(path, always or Status.UPDATED, messages)


def write_doc(path: Path, text: str) -> None:
    """Writes `text` to `path`, waiting a moment while another program (a virus scanner, an editor) holds the file."""
    for attempt in range(_WRITE_ATTEMPTS):
        try:
            with path.open("w", encoding="utf-8", newline="") as handle:
                handle.write(text)
            return
        except OSError:
            if attempt == _WRITE_ATTEMPTS - 1:
                raise
            time.sleep(_WRITE_WAIT_SECONDS)
