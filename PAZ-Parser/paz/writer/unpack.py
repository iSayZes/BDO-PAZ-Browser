"""Unpacks files to a folder and finds what changed in it for a repack.

An unpacked folder holds the files by their internal path and
`.pazmod/manifest.json` with the client they came from and each file's size,
SHA-256 and place in the archives. A repack compares the folder with it, so
only files that were edited, added or (when asked) deleted reach the client.
"""

from __future__ import annotations

import hashlib
import json
import logging
import os
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path

from bdo_models import PazEntry
from paz.bdo_paz_extract import sanitize_relative_path, trim_payload_padding
from paz.bdo_payload_reader import read_entry_payload

from .apply import Changes
from .errors import WriterError

MANIFEST_FOLDER = ".pazmod"
MANIFEST_NAME = "manifest.json"
_FORMAT = 1
# Files Windows and macOS put into folders on their own.
_SYSTEM_FILES = frozenset({"thumbs.db", "desktop.ini", ".ds_store"})
# A full disk fails every file left; the first ones tell why.
_MAX_LOGGED_FAILURES = 20

# Called with (files done, files in all); returns False to stop.
Progress = Callable[[int, int], bool]


@dataclass(frozen=True)
class UnpackedFile:
    size: int
    sha256: str
    # Archive name, offset, stored size and original size.
    row: tuple[str, int, int, int]


@dataclass(frozen=True)
class Manifest:
    client: int
    source: str
    files: dict[str, UnpackedFile]


@dataclass(frozen=True)
class UnpackCounts:
    unpacked: int = 0
    # Files the folder already had; they may hold edits.
    skipped: int = 0
    failed: int = 0


@dataclass(frozen=True)
class RepackPlan:
    changed: dict[str, Path]
    added: dict[str, Path]
    # Files of the manifest the folder no longer has.
    missing: tuple[str, ...]
    # Files outside any folder, which an archive cannot hold.
    ignored: tuple[str, ...]
    # Changed files the client holds in another version than the one that was unpacked.
    conflicts: tuple[str, ...]

    def changes(self, delete_missing: bool) -> Changes:
        return Changes(write={**self.changed, **self.added}, delete=frozenset(self.missing if delete_missing else ()))


def unpack_files(
    paz: Path, client: int, entries: Sequence[PazEntry], target: Path, progress: Progress | None = None,
) -> UnpackCounts:
    """Write `entries` into `target` and note them in its manifest.

    A file already there stays as it is, so unpacking more into a folder never
    overwrites an edit. Raises WriterError for a folder of another client.
    """
    manifest = read_manifest(target)
    if manifest is not None and manifest.client != client:
        raise WriterError("otherClientFolder", folder=target, unpacked=manifest.client, loaded=client)
    files = dict(manifest.files) if manifest is not None else {}
    unpacked = skipped = failed = 0
    try:
        for done, entry in enumerate(entries, 1):
            try:
                file = _unpack_file(paz, entry, target)
            except Exception:
                failed += 1
                if failed <= _MAX_LOGGED_FAILURES:
                    logging.warning("Could not unpack %s", entry.internal_path, exc_info=True)
            else:
                if file is None:
                    skipped += 1
                else:
                    unpacked += 1
                    files[_normal(entry.internal_path)] = file
            if progress is not None and not progress(done, len(entries)):
                break
    finally:
        _write_manifest(target, Manifest(client, str(paz), files))
    return UnpackCounts(unpacked, skipped, failed)


def plan_repack(folder: Path, client: int, read_current: Callable[[str], bytes | None]) -> RepackPlan:
    """What a repack of `folder` changes; `read_current` gives a file as the client holds it now.

    Raises WriterError without a manifest, or for a folder of another client.
    """
    manifest = read_manifest(folder)
    if manifest is None:
        raise WriterError("notUnpacked", folder=folder)
    if manifest.client != client:
        raise WriterError("otherClientFolder", folder=folder, unpacked=manifest.client, loaded=client)
    known = {path.lower(): path for path in manifest.files}
    changed: dict[str, Path] = {}
    added: dict[str, Path] = {}
    ignored: list[str] = []
    seen: set[str] = set()
    for name, path in _folder_files(folder):
        internal = known.get(name.lower())
        if internal is None:
            if "/" in name:
                added[name] = path
            else:
                ignored.append(name)
            continue
        seen.add(internal)
        if _digest(path.read_bytes()) != _key(manifest.files[internal]):
            changed[internal] = path
    missing = tuple(sorted(manifest.files.keys() - seen))
    conflicts = tuple(path for path in changed if _is_conflict(manifest.files[path], read_current(path)))
    return RepackPlan(changed, added, missing, tuple(ignored), conflicts)


def note_repacked(folder: Path, plan: RepackPlan, delete_missing: bool) -> None:
    """Update the manifest after a repack, so the next one starts from what the client now holds."""
    manifest = read_manifest(folder)
    if manifest is None:
        return
    gone = set(plan.missing) if delete_missing else set()
    files = {path: file for path, file in manifest.files.items() if path not in gone}
    for path, loose in {**plan.changed, **plan.added}.items():
        size, sha256 = _digest(loose.read_bytes())
        files[path] = UnpackedFile(size, sha256, files[path].row if path in files else ("", 0, 0, size))
    _write_manifest(folder, Manifest(manifest.client, manifest.source, files))


def read_manifest(folder: Path) -> Manifest | None:
    """The manifest of an unpacked folder, or None. Raises WriterError when it is unreadable."""
    path = folder / MANIFEST_FOLDER / MANIFEST_NAME
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if data["format"] != _FORMAT:
            raise ValueError(f"manifest format {data['format']}")
        files = {name: UnpackedFile(file["size"], file["sha256"], tuple(file["row"])) for name, file in data["files"].items()}
        return Manifest(int(data["client"]), str(data["source"]), files)
    except FileNotFoundError:
        return None
    except (ValueError, KeyError, TypeError, AttributeError) as ex:
        raise WriterError("badState", path=path) from ex


def _unpack_file(paz: Path, entry: PazEntry, target: Path) -> UnpackedFile | None:
    path = target / sanitize_relative_path(entry.internal_path)
    if path.exists():
        return None
    data = trim_payload_padding(read_entry_payload(paz / entry.archive_name, entry), entry)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    size, sha256 = _digest(data)
    return UnpackedFile(size, sha256, (entry.archive_name, entry.offset, entry.compressed_size, entry.uncompressed_size))


def _write_manifest(folder: Path, manifest: Manifest) -> None:
    path = folder / MANIFEST_FOLDER / MANIFEST_NAME
    path.parent.mkdir(parents=True, exist_ok=True)
    files = {name: vars(file) for name, file in sorted(manifest.files.items())}
    text = json.dumps({"format": _FORMAT, "client": manifest.client, "source": manifest.source, "files": files}, indent=1)
    temp = path.with_name(f"{path.name}.tmp")
    temp.write_text(text, encoding="utf-8")
    os.replace(temp, path)


def _folder_files(folder: Path) -> Iterable[tuple[str, Path]]:
    for path in sorted(folder.rglob("*")):
        relative = path.relative_to(folder)
        if path.is_file() and relative.parts[0] != MANIFEST_FOLDER and path.name.lower() not in _SYSTEM_FILES:
            yield relative.as_posix(), path


def _is_conflict(unpacked: UnpackedFile, current: bytes | None) -> bool:
    return current is None or _digest(current) != _key(unpacked)


def _digest(data: bytes) -> tuple[int, str]:
    return len(data), hashlib.sha256(data).hexdigest()


def _key(file: UnpackedFile) -> tuple[int, str]:
    return file.size, file.sha256


def _normal(path: str) -> str:
    return path.replace("\\", "/")
