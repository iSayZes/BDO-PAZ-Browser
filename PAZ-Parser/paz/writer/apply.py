"""Applies file changes to the archives of a client, and restores the originals.

A write works out what every touched archive must hold, from the untouched
archives and the edited files, builds the archives that change in
`_paz_mod/staging/`, reads them back (`verify.py`) and moves them into place
in one swap (`swap.py`).
"""

from __future__ import annotations

import logging
import shutil
from collections.abc import Mapping
from dataclasses import dataclass, field, replace
from pathlib import Path

from bdo_models import PazEntry, PazTable
from paz.bdo_paz_extract import trim_payload_padding
from paz.bdo_payload_reader import read_entry_payload

from .archive import ArchiveFile, ArchivePlan, plan_archive, plan_new_archive, read_archive_files
from .errors import WriterError
from .loc_file import LocKey
from .live_guard import is_live_client
from .meta_model import MetaModel, checked_new_path, edited_meta, parse_meta, serialize_meta
from .mod_folder import Digest, ModFolder, ModState, backup_folder, loose_files, read_state_file, remove_empty_folders
from .originals import archive_file, archive_path
from .payload import Payload, encode_payload
from .splice import WrittenArchive, splice_archive, write_flushed
from .swap import Move, clear_leftovers, run_swap, undo_swap
from .text_edits import TextWrite, is_loc_file, read_text_edits, restore_all_moves
from .verify import verify_staged

META_NAME = "pad00000.meta"
# Free space a write leaves on the disk.
_SPACE_MARGIN = 64 * 1024 * 1024

# A file's new content, or the loose file that holds it.
Content = bytes | Path


@dataclass(frozen=True)
class Changes:
    """What to do with files, by the internal path the app shows."""

    write: Mapping[str, Content] = field(default_factory=dict)
    delete: frozenset[str] = frozenset()
    # A LOC file is restored by its name alone.
    restore: frozenset[str] = frozenset()
    # LOC file name -> new texts by key, None for the original one.
    texts: Mapping[str, Mapping[LocKey, str | None]] = field(default_factory=dict)


@dataclass(frozen=True)
class ApplyReport:
    written: tuple[str, ...] = ()
    added: tuple[str, ...] = ()
    deleted: tuple[str, ...] = ()
    restored: tuple[str, ...] = ()
    # Archives that were replaced, added, put back or removed, by file name.
    archives: tuple[str, ...] = ()
    is_dry_run: bool = False

    @property
    def loc_files(self) -> tuple[str, ...]:
        """The LOC files that were changed or put back."""
        return tuple(filter(is_loc_file, (*self.written, *self.restored)))

    @property
    def is_empty(self) -> bool:
        return not (self.written or self.added or self.deleted or self.restored)


def apply_changes(
    paz: Path, changes: Changes, *, newest_client: int | None, allow_live: bool = False, dry_run: bool = False,
) -> ApplyReport:
    """Write `changes` into the client in `paz`; returns what changed.

    `newest_client` is `live_guard.newest_client()`, one of the signs of a live
    client. Such a client is only written with `allow_live`. A dry run builds and checks the archives, then
    drops them. Raises WriterError when the write is refused or fails; the
    client is then as it was before.
    """
    mod = ModFolder(paz)
    with mod.locked():
        try:
            undo_swap(mod)
            clear_leftovers(mod)
            loc_names = frozenset(filter(is_loc_file, changes.restore))
            files = replace(changes, restore=changes.restore - loc_names)
            write = _Write(mod, files) if files.write or files.delete or files.restore else None
            version = write.original.version if write is not None else _client_version(paz)
            if not allow_live and not dry_run and is_live_client(paz, version, newest_client):
                raise WriterError("liveClient", version=version)
            return _run(mod, write, TextWrite(mod, changes.texts, loc_names), dry_run)
        except OSError as ex:
            raise WriterError("fileError", message=ex) from ex
        finally:
            if not mod.journal.exists():
                clear_leftovers(mod)


def _run(mod: ModFolder, write: _Write | None, texts: TextWrite, dry_run: bool) -> ApplyReport:
    """Stage both parts of a write, then move them into place together."""
    report, moves = write.stage(dry_run) if write is not None else (ApplyReport(is_dry_run=dry_run), [])
    report = replace(report, written=report.written + texts.written, restored=report.restored + texts.restored)
    if dry_run or report.is_empty:
        return report
    run_swap(mod, moves + texts.stage())
    _remove_emptied(mod)
    logging.info("Wrote %d archives and %d LOC files in %s", len(report.archives), len(report.loc_files), mod.paz)
    return report


def _remove_emptied(mod: ModFolder) -> None:
    for folder in (mod.files, mod.original, mod.text, mod.original_text):
        remove_empty_folders(folder)


def _client_version(paz: Path) -> int:
    with (paz / META_NAME).open("rb") as file:
        return int.from_bytes(file.read(4), "little")


def read_backup(paz: Path, name: str) -> Changes:
    """The edits of the backup `name`, to apply again. Raises WriterError when there is none."""
    folder = backup_folder(paz, name)
    state = read_state_file(folder / ModFolder(paz).state_file.name)
    return Changes(
        write=loose_files(folder / "files"),
        delete=state.deleted if state is not None else frozenset(),
        texts={file: {key: saved.text for key, saved in edits.texts.items()} for file, edits in read_text_edits(folder / "text").items()},
    )


def recover_client(paz: Path) -> bool:
    """Undo a write that a crash cut off; True when there was one."""
    mod = ModFolder(paz)
    if not mod.journal.exists():
        return False
    with mod.locked():
        try:
            return undo_swap(mod)
        except OSError as ex:
            raise WriterError("fileError", message=ex) from ex


def restore_all(paz: Path, *, newest_client: int | None, allow_live: bool = False, keep_backup: bool = True) -> ApplyReport:
    """Put every original archive, the `.meta` and the LOC files back, without building anything.

    The edited files go to `_paz_mod/backups/` with `keep_backup`, else they
    are deleted. After a client update the originals are out of date; they are
    then dropped, and the client stays as the update left it.
    """
    mod = ModFolder(paz)
    with mod.locked():
        try:
            undo_swap(mod)
            clear_leftovers(mod)
            state = mod.read_state()
            aside = mod.new_backup_folder() if keep_backup else mod.trash / "edits"
            text_moves, loc_names = restore_all_moves(mod, aside / "text")
            if state is None and not loc_names:
                return ApplyReport()
            meta = (paz / META_NAME).read_bytes()
            is_current = state is None or Digest.of(meta) == state.written_meta
            version = int.from_bytes(meta[:4], "little")
            if is_current and not allow_live and is_live_client(paz, version, newest_client):
                raise WriterError("liveClient", version=version)
            moves: list[Move] = []
            restored: list[str] = []
            if state is not None:
                files = loose_files(mod.files)
                moves = _original_moves(mod, state) if is_current else _dropped_original_moves(mod)
                moves += [Move(_relative(mod, path), None, _relative(mod, aside / "files" / name)) for name, path in files.items()]
                moves.append(Move(_relative(mod, mod.state_file), None, _relative(mod, aside / mod.state_file.name)))
                restored = [*sorted(files), *sorted(state.deleted)]
            run_swap(mod, moves + text_moves)
            _remove_emptied(mod)
            archives = tuple(Path(move.target).name for move in moves if move.target.lower().endswith(".paz"))
            return ApplyReport(restored=(*restored, *loc_names), archives=archives if is_current else ())
        except OSError as ex:
            raise WriterError("fileError", message=ex) from ex


def _original_moves(mod: ModFolder, state: ModState) -> list[Move]:
    """Put back every file in `original/` and take the added archive away."""
    moves = [
        Move(path.name, _relative(mod, path), _relative(mod, mod.trash / path.name))
        for path in sorted(mod.original.iterdir(), key=lambda path: path.name.lower() == META_NAME)
    ]
    if state.added_archive is not None:
        added = archive_path(mod.paz, state.added_archive)
        moves.insert(0, Move(added.name, None, _relative(mod, mod.trash / added.name)))
    return moves


def _dropped_original_moves(mod: ModFolder) -> list[Move]:
    return [Move(_relative(mod, path), None, _relative(mod, mod.trash / path.name)) for path in sorted(mod.original.iterdir())]


def _relative(mod: ModFolder, path: Path) -> str:
    return path.relative_to(mod.paz).as_posix()


class _Write:
    """One write: the state it starts from, the edits it ends with, and the archives in between."""

    def __init__(self, mod: ModFolder, changes: Changes) -> None:
        self.mod = mod
        self.state = mod.read_state()
        self.meta_path = mod.paz / META_NAME
        current_meta = self.meta_path.read_bytes()
        if self.state is not None and Digest.of(current_meta) != self.state.written_meta:
            raise WriterError("clientChanged")
        original_path = mod.original / META_NAME if self.state is not None else self.meta_path
        self.original_meta = original_path.read_bytes()
        self.original = _parsed(self.original_meta, original_path)
        self.current = _parsed(current_meta, self.meta_path)
        # Edits by internal path in the letter case the archives use: before and after this write.
        self.old_files = loose_files(mod.files)
        self.old_deleted = self.state.deleted if self.state is not None else frozenset()
        self._stored: dict[str, bytes | None] = {}
        self.new_content: dict[str, bytes] = {}
        self._plan_edits(changes)

    # ── The edits ────────────────────────────────────────────────────────────

    def _plan_edits(self, changes: Changes) -> None:
        files: dict[str, Content] = dict(self.old_files)
        deleted = set(self.old_deleted)
        for name in changes.restore:
            shown = self._shown(name)
            files.pop(shown, None)
            deleted.discard(shown)
        for name in changes.delete:
            shown = self._shown(name)
            if shown not in files and self._stored_path(shown) is None:
                raise WriterError("noSuchFile", path=name)
            files.pop(shown, None)
            if self._stored_path(shown) is not None:
                deleted.add(shown)
        for name, content in changes.write.items():
            shown = self._shown(name)
            data = content if isinstance(content, bytes) else content.read_bytes()
            deleted.discard(shown)
            if self._is_original(shown, data):
                files.pop(shown, None)
            elif shown not in files or _content(files[shown]) != data:
                files[shown] = data
                self.new_content[shown] = data
        self.files = files
        self.deleted = frozenset(deleted)
        gone = (self.old_files.keys() | self.old_deleted) - files.keys() - deleted
        self.restored = {path for path in gone if self._stored_path(path) is not None}
        # An added file that goes away has no original to restore.
        self.dropped = gone - self.restored
        self.changed = self.new_content.keys() | gone | (self.deleted - self.old_deleted)

    def _shown(self, path: str) -> str:
        """`path` as the archives spell it, or as given for a new file."""
        path = path.replace("\\", "/")
        stored = self._stored_path(path)
        if stored is not None:
            return stored.decode("utf-8", errors="replace")
        return next((name for name in self.old_files if name.lower() == path.lower()), path)

    def _stored_path(self, path: str) -> bytes | None:
        if path not in self._stored:
            self._stored[path] = self.original.stored_path(path)
        return self._stored[path]

    def _is_original(self, path: str, data: bytes) -> bool:
        stored = self._stored_path(path)
        row = self.original.find(stored) if stored is not None else None
        if stored is None or row is None:
            return False
        archive, offset, stored_size, original_size = (int(value) for value in self.original.rows[row, 3:])
        if original_size != len(data):
            return False
        entry = PazEntry("", path, offset, stored_size, original_size, 0, 0)
        return trim_payload_padding(read_entry_payload(self._original_archive(archive), entry), entry) == data

    # ── The archives ─────────────────────────────────────────────────────────

    def stage(self, dry_run: bool) -> tuple[ApplyReport, list[Move]]:
        """Build and check the new archives; returns what changes and the moves that do it."""
        if not self.changed:
            return ApplyReport(is_dry_run=dry_run), []
        edits = self._edits_by_archive()
        changed_archives = {number for number in map(self._archive_of, self.changed) if number is not None}
        dirty = edits.keys() & changed_archives
        restored = {number for number in changed_archives - edits.keys() if self._saved_archive(number).exists()}
        added = {path: content for path, content in self.files.items() if self._stored_path(path) is None}
        self._check_space(dirty, added)
        self.mod.staging.mkdir(parents=True)

        tables: dict[int, PazTable] = {}
        moved: dict[int, ArchiveFile] = {}
        for number, paths in sorted(edits.items()):
            plan, written = self._build(number, paths, is_dirty=number in dirty)
            tables[number] = PazTable(number, written.checksum, written.size)
            rows = self.original.rows_of(number)
            for planned in plan.files:
                row = rows.get((planned.file.path, planned.old_offset)) if planned.old_offset is not None else None
                # A header row the `.meta` does not point at is a leftover of another repack.
                if row is not None:
                    moved[row] = planned.file
        added_number, added_plan = self._build_added(added, tables)
        meta = serialize_meta(edited_meta(
            self.original,
            archives=tables,
            moved=moved,
            deleted=[row for path in self.deleted if (row := self._row(path)) is not None],
            added=[(added_number, planned.file) for planned in added_plan.files] if added_number is not None and added_plan else (),
        ))
        write_flushed(self.mod.staging / META_NAME, meta)
        staged = {number: archive_path(self.mod.staging, number) for number in dirty}
        if added_number is not None and self._is_added_dirty(added):
            staged[added_number] = archive_path(self.mod.staging, added_number)
        verify_staged(self.mod.staging / META_NAME, staged, self._original_archive, self.files, self.deleted)

        moves = self._moves(staged, restored, added_number)
        report = ApplyReport(
            written=tuple(sorted(path for path in self.new_content if path not in added)),
            added=tuple(sorted(path for path in self.new_content if path in added)),
            deleted=tuple(sorted((self.deleted - self.old_deleted) | self.dropped)),
            restored=tuple(sorted(self.restored)),
            archives=tuple(sorted(Path(move.target).name for move in moves if move.target.lower().endswith(".paz"))),
            is_dry_run=dry_run,
        )
        if dry_run:
            return report, []
        self._stage_edits(meta, added_number)
        return report, moves + self._edit_moves()

    def _row(self, path: str) -> int | None:
        stored = self._stored_path(path)
        return self.original.find(stored) if stored is not None else None

    def _archive_of(self, path: str) -> int | None:
        row = self._row(path)
        return self.original.archive_of(row) if row is not None else None

    def _edits_by_archive(self) -> dict[int, set[str]]:
        """Archive number -> the replaced and deleted files in it."""
        edits: dict[int, set[str]] = {}
        for path in (*self.files, *self.deleted):
            number = self._archive_of(path)
            if number is not None:
                edits.setdefault(number, set()).add(path)
        return edits

    def _saved_archive(self, number: int) -> Path:
        return archive_path(self.mod.original, number)

    def _original_archive(self, number: int) -> Path:
        return archive_file(self.mod, number)

    def _build(self, number: int, paths: set[str], *, is_dirty: bool) -> tuple[ArchivePlan, WrittenArchive]:
        """The plan of archive `number` with its edits, staged when it changed since the last write."""
        source = self._original_archive(number)
        by_stored = {self._stored_path(path): path for path in paths}

        def replaced(stored: bytes) -> Payload | None:
            path = by_stored.get(stored)
            return encode_payload(path, _content(self.files[path])) if path in self.files else None

        deleted = {stored for stored, path in by_stored.items() if stored is not None and path in self.deleted}
        plan = plan_archive(read_archive_files(source), replaced, deleted)
        if is_dirty:
            return plan, splice_archive(source, archive_path(self.mod.staging, number), plan.head, plan.parts)
        return plan, self._unchanged(number, plan)

    def _build_added(self, added: Mapping[str, Content], tables: dict[int, PazTable]) -> tuple[int | None, ArchivePlan | None]:
        """The archive of the added files, one number above the client's own."""
        if not added:
            return None, None
        number = max(row.paz_file_id for row in self.original.archives) + 1
        if self.state is None or self.state.added_archive != number:
            if archive_path(self.mod.paz, number).exists():
                raise WriterError("archiveExists", name=archive_path(self.mod.paz, number).name)
        plan = plan_new_archive((checked_new_path(path), encode_payload(path, _content(data))) for path, data in added.items())
        if self._is_added_dirty(added):
            target = archive_path(self.mod.staging, number)
            written = splice_archive(target, target, plan.head, plan.parts)
        else:
            written = self._unchanged(number, plan)
        tables[number] = PazTable(number, written.checksum, written.size)
        return number, plan

    def _is_added_dirty(self, added: Mapping[str, Content]) -> bool:
        old_added = {path for path in self.old_files if self._stored_path(path) is None}
        return added.keys() != old_added or bool(added.keys() & self.new_content.keys())

    def _unchanged(self, number: int, plan: ArchivePlan) -> WrittenArchive:
        """The archive an earlier write left in the client, when it is the one `plan` describes."""
        table = next((row for row in self.current.archives if row.paz_file_id == number), None)
        path = archive_path(self.mod.paz, number)
        if table is None or table.size != plan.size or path.stat().st_size != plan.size:
            raise WriterError("clientChanged")
        return WrittenArchive(table.crc, table.size)

    def _check_space(self, dirty: set[int], added: Mapping[str, Content]) -> None:
        contents = sum(len(data) for data in self.new_content.values())
        archives = sum(self._original_archive(number).stat().st_size for number in dirty)
        # New content is written twice: into its archive and as a loose file.
        needed = archives + 2 * contents + len(self.original_meta) + sum(map(_size, added.values())) + _SPACE_MARGIN
        free = shutil.disk_usage(self.mod.paz).free
        if free < needed:
            megabyte = 1024 * 1024
            raise WriterError("diskFull", needed=f"{needed // megabyte:,}", free=f"{free // megabyte:,}")

    # ── The swap ─────────────────────────────────────────────────────────────

    @property
    def _has_edits(self) -> bool:
        return bool(self.files or self.deleted)

    def _stage_edits(self, meta: bytes, added_number: int | None) -> None:
        for path, data in self.new_content.items():
            target = self.mod.staging / "files" / path
            target.parent.mkdir(parents=True, exist_ok=True)
            write_flushed(target, data)
        if self._has_edits:
            state = ModState(Digest.of(self.original_meta), Digest.of(meta), self.deleted, added_number)
            write_flushed(self.mod.staging / self.mod.state_file.name, state.to_json().encode("utf-8"))

    def _moves(self, staged: Mapping[int, Path], restored: set[int], added_number: int | None) -> list[Move]:
        """The archives first, the `.meta` after them."""
        moves: list[Move] = []
        for number, source in sorted(staged.items()):
            target = archive_path(self.mod.paz, number)
            moves.append(Move(target.name, _relative(self.mod, source), self._aside(target, is_client_file=number != added_number)))
        for number in sorted(restored):
            saved = self._saved_archive(number)
            moves.append(Move(saved.name, _relative(self.mod, saved), _relative(self.mod, self.mod.trash / saved.name)))
        old_added = self.state.added_archive if self.state is not None else None
        if old_added is not None and added_number is None:
            target = archive_path(self.mod.paz, old_added)
            moves.append(Move(target.name, None, _relative(self.mod, self.mod.trash / target.name)))
        meta_source = self.mod.staging / META_NAME if self._has_edits else self.mod.original / META_NAME
        moves.append(Move(META_NAME, _relative(self.mod, meta_source), self._aside(self.meta_path, is_client_file=True)))
        return moves

    def _aside(self, target: Path, *, is_client_file: bool) -> str | None:
        """Where the file at `target` goes: `original/` the first time, `trash/` from then on."""
        if not target.exists():
            return None
        saved = self.mod.original / target.name
        is_first = is_client_file and not saved.exists()
        return _relative(self.mod, saved if is_first else self.mod.trash / target.name)

    def _edit_moves(self) -> list[Move]:
        moves: list[Move] = []
        files = _relative(self.mod, self.mod.files)
        trash = _relative(self.mod, self.mod.trash)
        for path in sorted(self.new_content):
            aside = f"{trash}/files/{path}" if path in self.old_files else None
            moves.append(Move(f"{files}/{path}", f"{_relative(self.mod, self.mod.staging)}/files/{path}", aside))
        moves.extend(Move(f"{files}/{path}", None, f"{trash}/files/{path}") for path in sorted(self.old_files.keys() - self.files.keys()))
        state_name = self.mod.state_file.name
        moves.append(Move(
            _relative(self.mod, self.mod.state_file),
            f"{_relative(self.mod, self.mod.staging)}/{state_name}" if self._has_edits else None,
            f"{trash}/{state_name}" if self.state is not None else None,
        ))
        return moves


def _parsed(data: bytes, path: Path) -> MetaModel:
    try:
        return parse_meta(data, path)
    except ValueError as ex:
        raise WriterError("badMeta", message=ex) from ex


def _content(content: Content) -> bytes:
    return content if isinstance(content, bytes) else content.read_bytes()


def _size(content: Content) -> int:
    return len(content) if isinstance(content, bytes) else content.stat().st_size
