"""The file table of one PAZ archive, and the plan of the archive that replaces it.

Layout: docs/file-formats/other/paz_archive.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable, Collection, Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path

from paz.bdo_checksum import pa_checksum
from paz.bdo_payload_reader import ice_decrypt_bytes, ice_encrypt_bytes

from .errors import WriterError
from .payload import Payload
from .splice import Part

_HEADER = struct.Struct("<III")
# File count and path block size: the header behind the checksum.
_HEADER_TAIL = struct.Struct("<II")
_ROW = struct.Struct("<6I")
_CHECKSUM_SIZE = 4
_U32_MAX = 0xFFFFFFFF


@dataclass(frozen=True)
class ArchiveFile:
    """A file of an archive: its path as stored and where its payload is."""

    path: bytes
    path_hash: int
    offset: int
    stored_size: int
    original_size: int

    @property
    def folder(self) -> bytes:
        return self.path[: self.path.rfind(b"/") + 1]


@dataclass(frozen=True)
class PlannedFile:
    """A file of the new archive, and its offset in the old one (None for a new file)."""

    file: ArchiveFile
    old_offset: int | None


@dataclass(frozen=True)
class ArchivePlan:
    """Everything `splice_archive` needs to write an archive, and the files it will hold."""

    head: bytes
    parts: tuple[Part, ...]
    files: tuple[PlannedFile, ...]
    size: int


def path_hash(path: bytes) -> int:
    """The hash a file's archive and `.meta` rows start with."""
    return pa_checksum(path)


def split_path(path: bytes) -> tuple[bytes, bytes]:
    """The folder with its trailing slash, and the file name."""
    cut = path.rfind(b"/") + 1
    return path[:cut], path[cut:]


def read_archive_files(archive: Path) -> tuple[ArchiveFile, ...]:
    """The files of `archive` in row order.

    Raises WriterError when its payloads do not sit back to back up to the end
    of the file: rebuilding such an archive would lose bytes.
    """
    size = archive.stat().st_size
    with archive.open("rb") as file:
        header = file.read(_HEADER.size)
        if len(header) != _HEADER.size:
            raise WriterError("badArchive", name=archive.name)
        _checksum, count, block_size = _HEADER.unpack(header)
        rows = file.read(count * _ROW.size)
        block = file.read(block_size)
    if len(rows) != count * _ROW.size or len(block) != block_size:
        raise WriterError("badArchive", name=archive.name)

    strings = ice_decrypt_bytes(block).split(b"\x00")
    files: list[ArchiveFile] = []
    expected = _HEADER.size + len(rows) + block_size
    for hash_value, folder, name, offset, stored, original in _ROW.iter_unpack(rows):
        if offset != expected or max(folder, name) >= len(strings):
            raise WriterError("badArchive", name=archive.name)
        files.append(ArchiveFile(strings[folder] + strings[name], hash_value, offset, stored, original))
        expected += stored
    if expected != size:
        raise WriterError("badArchive", name=archive.name)
    return tuple(files)


def plan_archive(
    files: Sequence[ArchiveFile],
    replaced: Callable[[bytes], Payload | None],
    deleted: Collection[bytes] = (),
) -> ArchivePlan:
    """The archive of `files` without the `deleted` paths, with the payloads `replaced` gives in place."""
    kept = [(file, replaced(file.path)) for file in files if file.path not in deleted]
    return _plan([(file.path, file.path_hash, payload, file) for file, payload in kept])


def plan_new_archive(files: Iterable[tuple[bytes, Payload]]) -> ArchivePlan:
    """An archive of new files, by path, so the files of a folder stay together."""
    return _plan([(path, path_hash(path), payload, None) for path, payload in sorted(files, key=lambda file: file[0])])


def _plan(entries: Sequence[tuple[bytes, int, Payload | None, ArchiveFile | None]]) -> ArchivePlan:
    strings: dict[bytes, int] = {}
    names: list[tuple[int, int]] = []
    for path, *_rest in entries:
        folder, name = split_path(path)
        names.append((strings.setdefault(folder, len(strings)), strings.setdefault(name, len(strings))))
    block = ice_encrypt_bytes(b"".join(text + b"\x00" for text in strings))

    offset = _HEADER.size + len(entries) * _ROW.size + len(block)
    rows: list[bytes] = []
    parts: list[Part] = []
    planned: list[PlannedFile] = []
    for (path, hash_value, payload, old), (folder_index, name_index) in zip(entries, names):
        if payload is not None:
            stored, original = len(payload.stored), payload.original_size
            parts.append(payload.stored)
        else:
            assert old is not None
            stored, original = old.stored_size, old.original_size
            _keep_run(parts, old.offset, stored)
        if offset + stored > _U32_MAX:
            raise WriterError("archiveTooLarge")
        rows.append(_ROW.pack(hash_value, folder_index, name_index, offset, stored, original))
        planned.append(PlannedFile(ArchiveFile(path, hash_value, offset, stored, original), old.offset if old else None))
        offset += stored
    head = _HEADER_TAIL.pack(len(entries), len(block)) + b"".join(rows) + block
    return ArchivePlan(head, tuple(parts), tuple(planned), offset)


def _keep_run(parts: list[Part], offset: int, size: int) -> None:
    """Add a kept payload to `parts`, joined to the run before it when the two touch."""
    last = parts[-1] if parts else None
    if isinstance(last, tuple) and last[0] + last[1] == offset:
        parts[-1] = (last[0], last[1] + size)
        return
    parts.append((offset, size))
