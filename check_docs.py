"""Check the format docs, and fit their layouts to the game files of a PAZ folder.

    python check_docs.py --staged                         # the docs in the commit (the pre-commit hook)
    python check_docs.py --files all                      # every doc, on the installed game only
    python check_docs.py --files buffsimply_bss.md,quest_dbss.md
    python check_docs.py --files all --versions 3537      # one of my test clients, in whichever region folder holds it
    python check_docs.py --files all --versions live,3537,3483
    python check_docs.py --files all --versions all       # the installed game, then every test client, newest first
    python check_docs.py --files all --versions all --from 2063  # resume a stopped run at client 2063 and go on to older ones
    python check_docs.py --files all --versions 2107 --jobs 4    # four worker processes instead of sixteen
    python check_docs.py --files all --versions all --recheck    # read every client again, also those checked before
    python check_docs.py --files all --paz-folder D:/old/Paz --client 3401

`--files` and `--versions` take lists with commas or spaces. Without
--versions or --paz-folder the check reads only the PAZ folder last opened in
the app, the installed game. It writes each doc's `## Versions` section,
docs/client-files.json and the compiled layouts in PAZ-Parser/handlers/_layouts/,
and exits 1 when it changed one, so the hook stops the commit for a review. A staged or named
doc not in the layout format yet is listed as skipped and never stops it.
Several docs or clients are checked on worker processes, sixteen (fewer on a smaller machine) unless --jobs says otherwise.
A client a doc's Versions already lists, read against the same layouts, is skipped once its bytes are in client-files.json;
--recheck reads it again (after a change to the walk, for one client or with
--versions all for every one).
See "Versions" in docs/format-docs.md.
"""

from __future__ import annotations

import argparse
import contextlib
import faulthandler
import io
import math
import multiprocessing
import os
import subprocess
import sys
import threading
import time
from collections import OrderedDict, deque
from collections.abc import Iterator, Sequence
from concurrent.futures import Future, ProcessPoolExecutor
from dataclasses import dataclass
from multiprocessing.process import BaseProcess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / "PAZ-Parser"), str(ROOT / "PAZ-Parser" / "handlers")]
# numpy's OpenBLAS commits buffers for every core when it is imported (740 MB on 32 cores), in each
# worker process. The check does no matrix math; one thread keeps the import at 24 MB. Workers inherit it.
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

from format_docs import TEMPLATE_PREFIX, converted_docs, doc_path  # noqa: E402
from format_docs.check_run import (  # noqa: E402
    Client,
    DocOutcome,
    Status,
    UnreadableFile,
    VersionsUpdate,
    apply_updates,
    check_and_measure,
    check_doc_file,
    write_doc,
)
from format_docs.client_files import ClientFiles, DocBytes, read_client_files, table_keys, write_client_files  # noqa: E402
from format_docs.compile_layouts import write_compiled  # noqa: E402
from format_docs.doc_index import IndexRows, index_rows  # noqa: E402

DOCS_DIR = ROOT / "docs" / "file-formats"
# Next to the archives, not in them (docs/file-formats/other/pad00000_meta.md).
PAZ_INDEX_FILE = "pad00000.meta"
DOCUMENTED = ROOT / "docs" / "documented-formats.md"
CLIENT_FILES = ROOT / "docs" / "client-files.json"
_HANDLER_PARSER = ("PAZ-Parser/handlers/_bss/", "PAZ-Parser/handlers/_dbss/")
# A private server or leaked client's .meta holds this in place of its client number.
_UNNUMBERED_CLIENT = 1
# My test clients: a folder per region (NAEU), in it one folder per official build named by its client number,
# with the archives in <region>/<client>/Paz.
TEST_CLIENTS = Path("F:/BDO Projects/_TestClient")
ALL = "all"
LIVE = "live"
# The options as they were named before --files and --versions.
OLD_OPTIONS = {"--all": "--files all", "--version": "--versions"}
GAME_PROCESS = "BlackDesert64.exe"
# Worker processes by default: half the 32 threads of my machine. With all 32 busy for a whole
# --versions all sweep its CPU crashed; 16 ran a sweep fine.
DEFAULT_JOBS = min(16, os.cpu_count() or 1)
# A run on worker processes writes the docs this often, at the end and when it stops: a write per doc per
# client is 250,000 writes for a sweep over every test client, each one a chance to meet a virus scanner.
FLUSH_SECONDS = 120
# Clients whose docs the workers check at once, and the PAZ indexes each worker keeps open. With one,
# the workers wait for every client's slowest doc (itemenchantbackendtest.dbss walks for 14 s).
CLIENTS_IN_FLIGHT = 3
# A run over few docs queues more clients, so that this many checks per worker are waiting: clients are
# finished in order, and the workers would run dry while the oldest one is still walked.
QUEUED_PER_WORKER = 2


class CheckError(Exception):
    pass


@dataclass(frozen=True)
class PazSource:
    """A PAZ folder to check, by its path and the client number Versions names it with."""

    root: str
    number: int


# Set in each worker process: the doc index, and the clients it opened last (at most CLIENTS_IN_FLIGHT).
_worker_rows: IndexRows = {}
_worker_clients: OrderedDict[PazSource, Client] = OrderedDict()


def main(argv: Sequence[str] | None = None) -> int:
    args = _arguments(argv)
    try:
        docs = _docs(args)
    except CheckError as error:
        print(f"check_docs: {error}", file=sys.stderr)
        return 1
    if args.staged:
        _warn_parser_without_doc()
    rows = index_rows(DOCUMENTED.read_text(encoding="utf-8"))
    pool = _pool(args, rows, len(docs))
    pending = PendingDocs(read_client_files(CLIENT_FILES), CLIENT_FILES, is_read_only=args.no_write)
    is_stopped = False
    try:
        is_stopped = _check_clients(docs, rows, _each_client(args, len(docs)), args, pool, pending)
    except CheckError as error:
        print(f"check_docs: {error}", file=sys.stderr)
        return 1
    finally:
        if pool is not None:
            pool.shutdown(cancel_futures=True)
        pending.flush()
    has_new_layouts = not args.no_write and _compile_layouts()
    return 1 if is_stopped or pending.has_new_client_files or has_new_layouts else 0


def _compile_layouts() -> bool:
    """Brings the layouts the Edit tab reads up to date with the docs; True when that changed a file."""
    changed = write_compiled()
    if changed:
        print(f"check_docs: {len(changed)} files in PAZ-Parser/handlers/_layouts/ updated, check and `git add` them", file=sys.stderr)
    return bool(changed)


class PendingDocs:
    """The Versions changes and doc bytes the checks hand back, kept here and written every `FLUSH_SECONDS`.

    Each client's changes are only collected; `flush` merges a doc's changes in one go and writes
    it, also when the run stops, so a stopped run loses at most `FLUSH_SECONDS` of clients, which the
    next run reads again. Merging per client parsed and rewrote every doc's Versions on one core
    between clients, which held up the workers. With `is_read_only` (`--no-write`) nothing is written:
    another run may be writing the same files.
    """

    def __init__(
        self, client_files: ClientFiles, client_files_path: Path, flush_seconds: float = FLUSH_SECONDS, *, is_read_only: bool = False
    ) -> None:
        self._is_read_only = is_read_only
        self.has_new_client_files = False
        self._client_files = client_files
        self._client_files_path = client_files_path
        self._updates: dict[Path, list[VersionsUpdate]] = {}
        # Per doc file name the bytes on each client read since the last flush; None where they are gone.
        self._measured: dict[str, dict[int, DocBytes | None]] = {}
        self._flush_seconds = flush_seconds
        self._last_flush = time.monotonic()

    def add(self, outcomes: Sequence[DocOutcome], client: int) -> None:
        for outcome in outcomes:
            if outcome.update is not None:
                self._updates.setdefault(outcome.doc, []).append(outcome.update)
            has_no_layout = outcome.update is not None and outcome.update.check.layout is None
            if outcome.measured is not None or has_no_layout:
                self._measured.setdefault(outcome.doc.name, {})[client] = outcome.measured

    def add_tables(self, source: PazSource) -> None:
        """Keeps the tables the client's `.meta` lists, unless client-files.json has them."""
        if source.number not in self._client_files.tables:
            self._client_files = self._client_files.with_tables(source.number, table_keys(_meta_file_names(source)))

    def is_measured(self, doc: Path, client: int) -> bool:
        """True when client-files.json has the bytes of `doc` on `client`."""
        return self._client_files.doc_bytes(doc.name, client) is not None

    def flush_if_due(self) -> None:
        if time.monotonic() - self._last_flush >= self._flush_seconds:
            self.flush()

    def flush(self) -> None:
        if self._is_read_only:
            return
        for doc, updates in self._updates.items():
            write_doc(doc, apply_updates(doc.read_text(encoding="utf-8"), updates))
        self._updates.clear()
        for name, measured in self._measured.items():
            self._client_files = self._client_files.with_doc_bytes(name, measured)
        self._measured.clear()
        if self._client_files.clients and write_client_files(self._client_files_path, self._client_files):
            self.has_new_client_files = True
            print(f"check_docs: {self._client_files_path.name} updated, check and `git add` it", file=sys.stderr)
        self._last_flush = time.monotonic()


def _pool(args: argparse.Namespace, rows: IndexRows, doc_count: int) -> ProcessPoolExecutor | None:
    """Worker processes for the doc checks, or None to check them in this process."""
    workers = _worker_count(args, doc_count)
    if workers <= 1 or args.docs_only:
        return None
    return ProcessPoolExecutor(workers, initializer=_start_worker, initargs=(rows,))


def _worker_count(args: argparse.Namespace, doc_count: int) -> int:
    """One worker per doc of each client, at most `--jobs`."""
    if args.versions == [ALL]:
        return args.jobs if doc_count else 0
    return min(args.jobs, doc_count * len(args.versions or [LIVE]))


def _clients_in_flight(jobs: int, doc_count: int) -> int:
    """How many clients to queue at once, so that `jobs` workers have `QUEUED_PER_WORKER` checks each."""
    return max(CLIENTS_IN_FLIGHT, math.ceil(jobs * QUEUED_PER_WORKER / max(doc_count, 1)))


def _check_clients(
    docs: Sequence[Path],
    rows: IndexRows,
    sources: Iterator[PazSource | None],
    args: argparse.Namespace,
    pool: ProcessPoolExecutor | None,
    pending: PendingDocs,
) -> bool:
    """Checks `docs` against each source and reports them in order; True when one of them stops the commit.

    On the pool, the docs of several clients are queued at once (`_clients_in_flight`), so the workers go
    on with the next client while one walks a large file of the last.
    """
    write = not args.no_write
    is_stopped = False
    max_in_flight = _clients_in_flight(args.jobs, len(docs))
    in_flight: deque[tuple[PazSource, list[Future[DocOutcome]]]] = deque()
    for source in sources:
        if pool is None or source is None:
            is_stopped |= _finish_client(docs, source, _outcomes(docs, rows, source, write, args.recheck, pending), pending)
            continue
        futures = [
            pool.submit(_check_in_worker, doc, source, write, args.recheck, pending.is_measured(doc, source.number)) for doc in docs
        ]
        if write:
            pending.add_tables(source)
        in_flight.append((source, futures))
        if len(in_flight) >= max_in_flight:
            is_stopped |= _finish_queued(docs, in_flight.popleft(), pending)
    while in_flight:
        is_stopped |= _finish_queued(docs, in_flight.popleft(), pending)
    return is_stopped


def _finish_queued(docs: Sequence[Path], queued: tuple[PazSource, list[Future[DocOutcome]]], pending: PendingDocs) -> bool:
    source, futures = queued
    return _finish_client(docs, source, [future.result() for future in futures], pending)


def _finish_client(docs: Sequence[Path], source: PazSource | None, outcomes: Sequence[DocOutcome], pending: PendingDocs) -> bool:
    """Reports one client's outcomes and keeps their Versions changes; True when one of them stops the commit."""
    if source is not None:
        pending.add(outcomes, source.number)
    pending.flush_if_due()
    for outcome in outcomes:
        _report(outcome)
    stopped = [outcome for outcome in outcomes if outcome.status.stops_commit]
    if any(outcome.status is Status.UPDATED for outcome in stopped):
        print("check_docs: Versions updated, check and `git add` again", file=sys.stderr)
    checked = "docs only" if source is None else f"client {source.number}"
    before = sum(outcome.status is Status.CHECKED_BEFORE for outcome in outcomes)
    skipped = f", {before} checked before" if before else ""
    print(f"check_docs: {len(docs)} docs, {checked}, {len(stopped)} to fix{skipped}", file=sys.stderr)
    return bool(stopped)


def _outcomes(
    docs: Sequence[Path], rows: IndexRows, source: PazSource | None, write: bool, recheck: bool, pending: PendingDocs
) -> list[DocOutcome]:
    """Each doc's outcome on `source`, in `docs` order, checked in this process."""
    if source is None:
        return [check_doc_file(doc, rows, None, write=write) for doc in docs]
    client = _open_client(source)
    if not write:
        return [check_doc_file(doc, rows, client, write=False, recheck=recheck) for doc in docs]
    pending.add_tables(source)
    return [check_and_measure(doc, rows, client, recheck=recheck, is_measured=pending.is_measured(doc, source.number)) for doc in docs]


def _start_worker(rows: IndexRows) -> None:
    global _worker_rows
    _worker_rows = rows
    faulthandler.enable()  # a worker that dies in native code prints where, instead of only breaking the pool
    parent = multiprocessing.parent_process()
    if parent is not None:
        threading.Thread(target=_exit_with, args=(parent,), daemon=True).start()


def _exit_with(parent: BaseProcess) -> None:
    """Ends the worker once `parent` ends: Windows leaves a killed process's children running, each holding its client."""
    parent.join()
    os._exit(1)


def _check_in_worker(doc: Path, source: PazSource, write: bool, recheck: bool = False, is_measured: bool = False) -> DocOutcome:
    """Checks one doc in a worker process, which keeps the clients in flight open and its progress lines quiet.

    The doc's Versions change comes back in the outcome for the main process to merge and write.
    """
    client = _worker_client(source)
    if not write:
        return check_doc_file(doc, _worker_rows, client, write=False, recheck=recheck)
    return check_and_measure(doc, _worker_rows, client, recheck=recheck, is_measured=is_measured)


def _worker_client(source: PazSource) -> Client:
    """`source` opened in this worker; the oldest client is let go once more than `CLIENTS_IN_FLIGHT` are open."""
    client = _worker_clients.get(source)
    if client is not None:
        _worker_clients.move_to_end(source)
        return client
    while len(_worker_clients) >= CLIENTS_IN_FLIGHT:
        _worker_clients.popitem(last=False)
    client = _open_client(source, quiet=True)
    _worker_clients[source] = client
    return client


def _arguments(argv: Sequence[str] | None) -> argparse.Namespace:
    argv = sys.argv[1:] if argv is None else argv
    # Without allow_abbrev=False argparse would read the old --version as --versions.
    parser = argparse.ArgumentParser(description="Check the format docs and fit them to the game files.", allow_abbrev=False)
    for old, new in OLD_OPTIONS.items():
        if any(arg.split("=")[0] == old for arg in argv):
            parser.error(f"{old} is now {new}")
    which = parser.add_mutually_exclusive_group()
    which.add_argument("--staged", action="store_true", help="The docs staged for commit")
    which.add_argument("--files", nargs="+", metavar="DOC", help=f"Doc file names, e.g. buffsimply_bss.md,quest_dbss.md, or {ALL} for every doc in the layout format")
    parser.add_argument("loose", nargs="*", help=argparse.SUPPRESS)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--paz-folder", help="A PAZ folder other than the one last opened in the app")
    source.add_argument(
        "--versions", nargs="+", metavar="CLIENT",
        help=f"Test clients in {TEST_CLIENTS} by client number, e.g. 3561,3537, {LIVE} for the installed game, "
        f"or {ALL} for the installed game and every test client (default: {LIVE})",
    )
    source.add_argument("--docs-only", action="store_true", help="Skip the game files")
    parser.add_argument("--client", type=int, help="The client number of --paz-folder, when its .meta does not hold it")
    parser.add_argument("--from", dest="first", type=int, help=f"With --versions {ALL}: start at this client number and go on to older ones, to resume a stopped run")
    parser.add_argument("--to", dest="last", type=int, help=f"With --versions {ALL}: stop after this client number, the oldest one checked")
    parser.add_argument("--no-write", action="store_true", help="Report which layout fits; leave Versions and client-files.json as they are")
    parser.add_argument(
        "--recheck", action="store_true", help="Read the clients again that a doc's Versions already list against the same layouts"
    )
    parser.add_argument(
        "--jobs", type=int, default=DEFAULT_JOBS, help=f"Worker processes for the doc checks; 1 checks them here (default: {DEFAULT_JOBS})"
    )
    args = parser.parse_args(argv)
    if args.loose:
        parser.error(f"name the docs with --files, e.g. --files {','.join(args.loose)}")
    if not args.staged and args.files is None:
        parser.error("pass --files or --staged")
    args.files = _listed(parser, "--files", args.files)
    args.versions = _listed(parser, "--versions", args.versions)
    unknown = [version for version in args.versions or [] if version not in (ALL, LIVE) and not version.isdigit()]
    if unknown:
        parser.error(f"--versions takes client numbers, {LIVE} or {ALL}, not {', '.join(unknown)}")
    if args.client is not None and not args.paz_folder:
        parser.error("--client needs --paz-folder")
    for flag, value in (("--from", args.first), ("--to", args.last)):
        if value is not None and args.versions != [ALL]:
            parser.error(f"{flag} needs --versions {ALL}")
    if args.first is not None and args.last is not None and args.last > args.first:
        parser.error("--to names an older client than --from")
    if args.jobs < 1:
        parser.error("--jobs needs at least 1")
    return args


def _listed(parser: argparse.ArgumentParser, flag: str, values: Sequence[str] | None) -> list[str] | None:
    """`values` split at their commas, each entry once; None when the option is not given."""
    if values is None:
        return None
    entries = list(dict.fromkeys(entry for value in values for entry in value.split(",") if entry))
    if not entries:
        parser.error(f"{flag} is empty")
    if ALL in entries and len(entries) > 1:
        parser.error(f"{flag} takes {ALL} or a list, not both")
    return entries


def _docs(args: argparse.Namespace) -> list[Path]:
    if args.files == [ALL]:
        return list(converted_docs(DOCS_DIR))
    if args.staged:
        staged = _git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "--", "docs/file-formats/*.md")
        return [ROOT / name for name in staged if not Path(name).name.startswith(TEMPLATE_PREFIX)]
    paths = [doc_path(DOCS_DIR, Path(name).name) for name in args.files]
    missing = [path.name for path in paths if not path.is_file()]
    if missing:
        raise CheckError(f"no such doc: {', '.join(missing)}")
    return paths


def _each_client(args: argparse.Namespace, doc_count: int) -> Iterator[PazSource | None]:
    """The clients to check, opened one at a time: those `--versions` names, or the installed game or other folder.

    `--versions all` goes newest first and starts with the installed game, unless the game is running, a test
    client has its number or it is outside `--from` / `--to`. Sizes come from the newest client of a layout,
    so after a layout renumber each stale size row is dropped before an older client's row could merge into it.
    """
    if args.versions is None:
        source = _source(args.paz_folder, args.client, args.docs_only)
        if source is not None and not args.paz_folder:
            print(f"check_docs: checking {doc_count} docs on client {source.number} (installed game)", file=sys.stderr)
        yield source
        return
    if args.versions != [ALL]:
        for source in _named_clients(args.versions):
            print(f"check_docs: checking {doc_count} docs on client {source.number} ({source.root})", file=sys.stderr)
            yield source
        return
    folders = client_folders(TEST_CLIENTS, None, args.first, args.last)
    yield from _live_client({number for number, _ in folders}, args.first, args.last)
    for number, paz in folders:
        wrong = _wrong_number(number, paz)
        if wrong:
            print(f"check_docs: skipped {wrong}", file=sys.stderr)
            continue
        print(f"check_docs: client {number} ({paz})", file=sys.stderr)
        yield PazSource(str(paz), number)


def _named_clients(versions: Sequence[str]) -> list[PazSource]:
    """The clients of a `--versions` list, newest first; one that is missing stops the run before the first check."""
    numbers = [int(version) for version in versions if version != LIVE]
    folders = client_folders(TEST_CLIENTS, numbers) if numbers else []
    for number, paz in folders:
        wrong = _wrong_number(number, paz)
        if wrong:
            raise CheckError(wrong)
    sources = [PazSource(str(paz), number) for number, paz in folders]
    if LIVE in versions:
        live = _source(None, None, False)
        if live is None:
            raise CheckError(f"--versions {LIVE} needs a PAZ folder opened in the app")
        if live.number in numbers:
            print(f"check_docs: skipped the live client, test client {live.number} has its number", file=sys.stderr)
        else:
            sources.append(live)
    return sorted(sources, key=lambda source: -source.number)


def _wrong_number(number: int, paz: Path) -> str | None:
    """What is wrong when the .meta of test client `number` holds another client, else None."""
    meta = _meta_client(paz)
    return None if meta == number else f"{paz.parent.name}: its .meta says client {meta}, not {number}"


def _live_client(test_clients: set[int], first: int | None, last: int | None) -> Iterator[PazSource]:
    """The PAZ folder last opened in the app, when the game is closed, no test client has its number and it is in `first` to `last`."""
    from cli.errors import CliError
    from cli.session import resolve_paz_root

    if _is_game_running():
        print(f"check_docs: skipped the live client, {GAME_PROCESS} is running", file=sys.stderr)
        return
    try:
        root = resolve_paz_root(None)
    except CliError as error:
        print(f"check_docs: skipped the live client: {error}", file=sys.stderr)
        return
    number = _meta_client(root)
    if number in test_clients:
        print(f"check_docs: skipped the live client, test client {number} has its number", file=sys.stderr)
        return
    if not _in_range(number, first, last):
        print(f"check_docs: skipped the live client {number}, the run covers clients{_range_text(first, last)}", file=sys.stderr)
        return
    print(f"check_docs: live client {number} ({root})", file=sys.stderr)
    yield PazSource(str(root), number)


def _is_game_running() -> bool:
    """True when the game's process is in the Windows task list."""
    try:
        done = subprocess.run(
            ["tasklist", "/FI", f"IMAGENAME eq {GAME_PROCESS}", "/NH", "/FO", "CSV"],
            capture_output=True, text=True, check=False,
        )
    except OSError as error:
        raise CheckError(f"cannot list the running programs: {error}") from error
    return GAME_PROCESS.lower() in done.stdout.lower()


def client_folders(
    root: Path, numbers: Sequence[int] | None, first: int | None = None, last: int | None = None
) -> list[tuple[int, Path]]:
    """The `<region>/<client>/Paz` folders under `root`, newest first: those of `numbers`, or for None every client of every region.

    With None, `first` drops the folders newer than that client, `last` the ones older than it.
    """
    found = _region_clients(root)
    if numbers is None:
        found = [(number, paz) for number, paz in found if _in_range(number, first, last)]
        if not found:
            raise CheckError(f"no <region>/<client>/Paz folder in {root}{_range_text(first, last)}")
        return found[::-1]
    missing = sorted(set(numbers) - {number for number, _ in found}, reverse=True)
    if missing:
        raise CheckError(f"no test client {', '.join(map(str, missing))} in a region folder of {root} ({LIVE} is the installed game)")
    return [(number, paz) for number, paz in found if number in numbers][::-1]


def _in_range(number: int, first: int | None, last: int | None) -> bool:
    """True when client `number` is at or before `first` and at or after `last`; None is no bound."""
    return (first is None or number <= first) and (last is None or number >= last)


def _range_text(first: int | None, last: int | None) -> str:
    bounds = [text for bound, text in ((first, f"at or before client {first}"), (last, f"at or after client {last}")) if bound is not None]
    return f" {' and '.join(bounds)}" if bounds else ""


def _region_clients(root: Path) -> list[tuple[int, Path]]:
    """Every `<region>/<client>/Paz` folder under `root`, oldest client first.

    Each folder under `root` is a region (`NAEU`). Versions names a client by its number alone, so one
    number in two regions is an error, and so is a client folder left directly under `root`.
    """
    if not root.is_dir():
        raise CheckError(f"no test client folder {root}")
    found: dict[int, Path] = {}
    for region in sorted(folder for folder in root.iterdir() if folder.is_dir()):
        if (region / "Paz").is_dir():
            raise CheckError(f"{region} is a client, not a region; move it to {root}/<region>/{region.name}")
        for client in sorted(region.iterdir()):
            if not (client.name.isdigit() and (client / "Paz").is_dir()):
                continue
            number = int(client.name)
            if number in found:
                raise CheckError(f"client {number} is in {found[number].parent.parent.name} and {region.name}; Versions names a client by its number alone")
            found[number] = client / "Paz"
    return sorted(found.items())


def _meta_client(paz: Path) -> int:
    """The client number `paz`'s .meta holds, read without loading the archives."""
    from paz.bdo_cache import read_meta_version
    from paz.bdo_paz_extract import find_single_meta_file

    try:
        return read_meta_version(find_single_meta_file(paz))
    except (OSError, ValueError) as error:
        raise CheckError(f"cannot read the client number of {paz}: {error}") from error


def _meta_file_names(source: PazSource) -> frozenset[str]:
    """The lower-case name of every file the client's `.meta` lists."""
    from paz.bdo_meta_reader import read_meta_file_names
    from paz.bdo_paz_extract import find_single_meta_file

    try:
        return read_meta_file_names(find_single_meta_file(Path(source.root)))
    except (OSError, ValueError) as error:
        raise CheckError(f"cannot read the file list of {source.root}: {error}") from error


def _source(paz_folder: str | None, number: int | None, docs_only: bool) -> PazSource | None:
    """The PAZ folder to fit the docs to, found without loading its archives, or None to run the doc rules only."""
    if docs_only:
        return None
    from cli.errors import CliError
    from cli.session import resolve_paz_root

    try:
        root = resolve_paz_root(paz_folder)
    except CliError as error:
        if paz_folder:
            raise CheckError(str(error)) from error
        print(f"check_docs: no PAZ folder ({error}); game check skipped", file=sys.stderr)
        return None
    client = number if number is not None else _meta_client(root)
    if client == _UNNUMBERED_CLIENT:
        raise CheckError(f"the .meta of {root} says client {_UNNUMBERED_CLIENT}; pass its real number with --client")
    return PazSource(str(root), client)


def _open_client(source: PazSource, quiet: bool = False) -> Client:
    """Reads `source`'s files by name, loading its PAZ index on the first read.

    A client every doc checked before is never loaded. The payload cache is emptied before the
    index loads: the last client's files are of no use to this one. `quiet` drops the loading
    lines, which each worker would print once. The PAZ index itself (`pad00000.meta`) is not in
    the archives; it is read from the folder without loading anything.
    """
    from cli.errors import CliError
    from cli.game_files import GameFiles
    from paz.bdo_payload_cache import clear_payload_cache

    opened: list[GameFiles] = []
    listed: list[frozenset[str]] = []

    def read_file(name: str) -> bytes | None:
        if name.lower() == PAZ_INDEX_FILE:
            index = Path(source.root) / name
            return index.read_bytes() if index.is_file() else None
        if not opened:
            clear_payload_cache()
            try:
                with contextlib.redirect_stderr(io.StringIO()) if quiet else contextlib.nullcontext():
                    opened.append(GameFiles.open(source.root))
            except CliError as error:
                raise CheckError(str(error)) from error
        try:
            return opened[0].read(name)
        except CliError as error:
            raise UnreadableFile(str(error)) from error

    def lists_file(name: str) -> bool:
        if not listed:
            listed.append(_meta_file_names(source))
        # By file name alone, as most docs name their files. A path whose name another folder
        # holds too counts as listed, so the client stays unchecked instead of reading No file.
        return name.rsplit("/", 1)[-1].lower() in listed[0]

    return Client(source.number, read_file, lists_file)


def _warn_parser_without_doc() -> None:
    staged = _git("diff", "--cached", "--name-only", "--diff-filter=ACMR")
    docs = {Path(name).stem for name in staged if name.startswith("docs/file-formats/")}
    for name in staged:
        if not (name.startswith(_HANDLER_PARSER) and name.endswith("/parser.py")):
            continue
        folder = name.split("/")[3]
        ext = name.split("/")[2].lstrip("_")
        if f"{folder}_{ext}" not in docs and doc_path(DOCS_DIR, f"{folder}_{ext}.md").is_file():
            print(f"check_docs: parser of {folder}.{ext} changed, its doc is not in this commit", file=sys.stderr)


def _report(outcome: DocOutcome) -> None:
    if outcome.status in (Status.OK, Status.CHECKED_BEFORE) and not outcome.messages:
        return
    print(f"{outcome.doc.name}: {outcome.status.value}", file=sys.stderr)
    for message in outcome.messages:
        print(f"  {message}", file=sys.stderr)


def _git(*args: str) -> list[str]:
    done = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=False)
    if done.returncode != 0:
        raise CheckError(f"git {' '.join(args)} failed: {done.stderr.strip()}")
    return [line for line in done.stdout.splitlines() if line]


if __name__ == "__main__":
    sys.exit(main())
