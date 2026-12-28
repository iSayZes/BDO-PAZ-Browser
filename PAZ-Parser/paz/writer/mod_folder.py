"""The `_paz_mod` folder next to the archives: the edited files, the originals and the state.

    <paz>/_paz_mod/
        files/<internal path>   each edited or added file, the only record of an edit
        original/               the untouched `.meta` and every archive the writer replaced
        text/<LOC file>.json    the changed texts of a LOC file (`text_edits.py`)
        original_text/          the untouched LOC files
        state.json              deleted files, the added archive, digests of both `.meta` files
        backups/<date>_<time>/  edits set aside by a restore, with their state.json
        staging/, trash/        a running write; journal.json makes it undoable (`swap.py`)
        lock                    held while a write runs
"""

from __future__ import annotations

import contextlib
import hashlib
import json
import logging
import os
import sys
import time
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

from .errors import WriterError

MOD_FOLDER = "_paz_mod"
_STATE_FORMAT = 1


@dataclass(frozen=True)
class Digest:
    """Size and SHA-256 of a file's content."""

    size: int
    sha256: str

    @classmethod
    def of(cls, data: bytes) -> Digest:
        return cls(len(data), hashlib.sha256(data).hexdigest())


@dataclass(frozen=True)
class ModState:
    # The `.meta` the client came with, and the one the writer put in its place.
    original_meta: Digest
    written_meta: Digest
    deleted: frozenset[str] = frozenset()
    # Number of the archive that holds the added files, or None.
    added_archive: int | None = None

    def to_json(self) -> str:
        return json.dumps({
            "format": _STATE_FORMAT,
            "original_meta": vars(self.original_meta),
            "written_meta": vars(self.written_meta),
            "deleted": sorted(self.deleted),
            "added_archive": self.added_archive,
        }, indent=2)


@dataclass(frozen=True)
class ModFolder:
    paz: Path

    @property
    def root(self) -> Path:
        return self.paz / MOD_FOLDER

    @property
    def files(self) -> Path:
        return self.root / "files"

    @property
    def original(self) -> Path:
        return self.root / "original"

    @property
    def text(self) -> Path:
        return self.root / "text"

    @property
    def original_text(self) -> Path:
        return self.root / "original_text"

    @property
    def state_file(self) -> Path:
        return self.root / "state.json"

    @property
    def backups(self) -> Path:
        return self.root / "backups"

    @property
    def staging(self) -> Path:
        return self.root / "staging"

    @property
    def trash(self) -> Path:
        return self.root / "trash"

    @property
    def journal(self) -> Path:
        return self.root / "journal.json"

    def read_state(self) -> ModState | None:
        """The state of the edits; None when the client is untouched. Raises WriterError when it is unreadable."""
        return read_state_file(self.state_file)

    @contextlib.contextmanager
    def locked(self) -> Iterator[None]:
        """Hold the lock file; raises WriterError while another process holds it. A crash frees it."""
        self.root.mkdir(exist_ok=True)
        lock = self.root / "lock"
        with lock.open("a+b") as file:
            try:
                _lock(file.fileno())
            except OSError as ex:
                raise WriterError("busy") from ex
            yield
        if [path.name for path in self.root.iterdir()] == [lock.name]:
            # Nothing is edited, so the client folder goes back to what it was.
            with contextlib.suppress(OSError):
                lock.unlink()
                self.root.rmdir()

    def new_backup_folder(self) -> Path:
        """A path for a backup, named by the time, that does not exist yet."""
        stamp = time.strftime("%Y-%m-%d_%H%M%S")
        candidates = (self.backups / (stamp if n == 1 else f"{stamp}_{n}") for n in range(1, 1000))
        return next(path for path in candidates if not path.exists())


def read_state_file(path: Path) -> ModState | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if data["format"] != _STATE_FORMAT:
            raise ValueError(f"state format {data['format']}")
        return ModState(
            Digest(**data["original_meta"]), Digest(**data["written_meta"]), frozenset(data["deleted"]), data["added_archive"],
        )
    except FileNotFoundError:
        return None
    except (ValueError, KeyError, TypeError) as ex:
        raise WriterError("badState", path=path) from ex


def loose_files(folder: Path) -> dict[str, Path]:
    """Internal path -> loose file for every file under `folder`."""
    if not folder.is_dir():
        return {}
    return {path.relative_to(folder).as_posix(): path for path in sorted(folder.rglob("*")) if path.is_file()}


def edited_files(paz: Path) -> dict[str, str]:
    """Internal path or LOC file name -> `changed` or `deleted` for every edit in the client; empty for an untouched one.

    An unreadable state is logged and reads as no edits: this only marks files in the UI.
    """
    mod = ModFolder(paz)
    try:
        state = mod.read_state()
    except WriterError:
        logging.warning("Could not read the edits of %s", paz, exc_info=True)
        return {}
    texts = dict.fromkeys(_text_files(mod.text), "changed")
    if state is None:
        return texts
    return {**dict.fromkeys(loose_files(mod.files), "changed"), **dict.fromkeys(state.deleted, "deleted"), **texts}


def _text_files(folder: Path) -> list[str]:
    """The LOC files that have a list of edits in `folder`."""
    return [path.name.removesuffix(".json") for path in sorted(folder.glob("*.loc.json"))] if folder.is_dir() else []


def list_backups(paz: Path) -> list[dict]:
    """The edits set aside by restores, newest first: folder name and how many files were changed."""
    folder = ModFolder(paz).backups
    if not folder.is_dir():
        return []
    names = sorted((path.name for path in folder.iterdir() if path.is_dir()), reverse=True)
    return [{"name": name, "files": len(loose_files(folder / name / "files")) + len(_text_files(folder / name / "text"))} for name in names]


def backup_folder(paz: Path, name: str) -> Path:
    """The folder of the backup `name`. Raises WriterError when there is none."""
    mod = ModFolder(paz)
    folder = mod.backups / name
    if folder.parent != mod.backups or not folder.is_dir():
        raise WriterError("noBackup", name=name)
    return folder


def remove_empty_folders(folder: Path) -> None:
    """Delete the folders under `folder`, and `folder` itself, that hold no file."""
    if not folder.is_dir():
        return
    for path in sorted((path for path in folder.rglob("*") if path.is_dir()), reverse=True):
        with contextlib.suppress(OSError):  # rmdir refuses a folder that holds something
            path.rmdir()
    with contextlib.suppress(OSError):
        folder.rmdir()


if sys.platform == "win32":
    import msvcrt

    def _lock(descriptor: int) -> None:
        os.lseek(descriptor, 0, os.SEEK_SET)
        msvcrt.locking(descriptor, msvcrt.LK_NBLCK, 1)
else:
    import fcntl

    def _lock(descriptor: int) -> None:
        fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
