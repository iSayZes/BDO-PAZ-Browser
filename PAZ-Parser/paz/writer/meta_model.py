"""`pad00000.meta` as a model that writes back byte for byte, and its edits.

Layout: docs/file-formats/other/pad00000_meta.md. Names stay raw bytes, since
a few are CP949. The file rows are a numpy array: a client has about 880,000.
"""

from __future__ import annotations

import struct
from collections.abc import Collection, Mapping, Sequence
from dataclasses import dataclass
from functools import cached_property
from pathlib import Path

import numpy as np
import numpy.typing as npt

from bdo_models import PazTable
from paz.bdo_meta_reader import meta_tables
from paz.bdo_payload_reader import ice_encrypt_bytes

from .archive import ArchiveFile, path_hash, split_path
from .errors import WriterError

_HEADER = struct.Struct("<II")
_ARCHIVE_ROW = struct.Struct("<III")
_COUNT = struct.Struct("<I")
_FOLDER_HEAD = struct.Struct("<II")
_ROW_DTYPE = np.dtype("<u4")
_ROW_FIELDS = 7
# Columns of a file row.
_HASH, _FOLDER, _NAME, _ARCHIVE, _OFFSET = range(5)
# What `decode(errors="replace")` puts in place of a byte that is not UTF-8.
_REPLACEMENT = "�"

Rows = npt.NDArray[np.uint32]
# (path as stored, archive number, the file's place in it)
AddedFile = tuple[int, ArchiveFile]


@dataclass(frozen=True)
class Folder:
    path: bytes
    first_name: int
    name_count: int


@dataclass(frozen=True)
class MetaModel:
    version: int
    archives: tuple[PazTable, ...]
    # path hash, folder index, name index, archive, offset, stored size, original size.
    rows: Rows
    folders: tuple[Folder, ...]
    names: tuple[bytes, ...]

    @cached_property
    def folder_indexes(self) -> dict[bytes, int]:
        return {folder.path: index for index, folder in enumerate(self.folders)}

    def path(self, row: int) -> bytes:
        return self.folders[self.rows[row, _FOLDER]].path + self.names[self.rows[row, _NAME]]

    def find(self, path: bytes) -> int | None:
        """The row of the file at `path`, bytes as stored, or None."""
        rows = np.flatnonzero(self.rows[:, _HASH] == path_hash(path))
        return next((int(row) for row in rows if self.path(int(row)) == path), None)

    def stored_path(self, path: str) -> bytes | None:
        """The stored bytes of the path the app shows as `path`, in lower case when that is how it is stored."""
        for text in dict.fromkeys((path, path.lower())):
            raw = text.encode("utf-8")
            if self.find(raw) is not None:
                return raw
        return self._undecodable_path(path) if _REPLACEMENT in path else None

    def _undecodable_path(self, path: str) -> bytes | None:
        """A path with bytes that are not UTF-8, found by how it decodes."""
        folder_text, _, name_text = path.rpartition("/")
        for folder in self.folders:
            if folder.path.decode("utf-8", errors="replace") != f"{folder_text}/":
                continue
            for name in self.names[folder.first_name : folder.first_name + folder.name_count]:
                if name.decode("utf-8", errors="replace") == name_text:
                    return folder.path + name
        return None

    def archive_of(self, row: int) -> int:
        return int(self.rows[row, _ARCHIVE])

    def rows_of(self, archive: int) -> dict[tuple[bytes, int], int]:
        """(path, offset) -> row of every file in `archive`."""
        rows = np.flatnonzero(self.rows[:, _ARCHIVE] == archive)
        return {(self.path(int(row)), int(self.rows[row, _OFFSET])): int(row) for row in rows}


def read_meta(path: Path) -> MetaModel:
    return parse_meta(path.read_bytes(), path)


def parse_meta(data: bytes, path: Path) -> MetaModel:
    """The model of a `.meta`; `path` names it in errors. Raises ValueError when it breaks the format."""
    row_bytes, folder_block, name_block = meta_tables(data, path)
    version, archive_count = _HEADER.unpack_from(data)
    archives = tuple(
        PazTable(*_ARCHIVE_ROW.unpack_from(data, _HEADER.size + index * _ARCHIVE_ROW.size)) for index in range(archive_count)
    )
    folders = _folders(folder_block, path)
    name_count = folders[-1].first_name + folders[-1].name_count if folders else 0
    names = name_block.split(b"\x00", name_count)
    if len(names) != name_count + 1 or any(names[-1]):
        raise ValueError(f"The name block does not hold the {name_count} names of its folders in {path}")
    rows = np.frombuffer(row_bytes, dtype=_ROW_DTYPE).astype(np.uint32).reshape(-1, _ROW_FIELDS)
    if len(rows) and (rows[:, _FOLDER].max() >= len(folders) or rows[:, _NAME].max() >= name_count):
        raise ValueError(f"A file row points past the folder or name block in {path}")
    return MetaModel(version, archives, rows, folders, tuple(names[:-1]))


def serialize_meta(model: MetaModel) -> bytes:
    folder_block = b"".join(
        _FOLDER_HEAD.pack(folder.first_name, folder.name_count) + folder.path + b"\x00" for folder in model.folders
    )
    return b"".join((
        _HEADER.pack(model.version, len(model.archives)),
        *(_ARCHIVE_ROW.pack(row.paz_file_id, row.crc, row.size) for row in model.archives),
        _COUNT.pack(len(model.rows)),
        model.rows.astype(_ROW_DTYPE).tobytes(),
        _encrypted_block(folder_block),
        _encrypted_block(b"".join(name + b"\x00" for name in model.names)),
    ))


def edited_meta(
    model: MetaModel,
    *,
    archives: Mapping[int, PazTable],
    moved: Mapping[int, ArchiveFile],
    deleted: Collection[int] = (),
    added: Sequence[AddedFile] = (),
) -> MetaModel:
    """`model` with new archive rows, moved and deleted file rows and added files.

    `moved` and `deleted` hold row numbers of `model`. A new file's row goes in
    at its place in the hash order, its name at the end of its folder's names.
    """
    rows = model.rows.copy()
    for row, file in moved.items():
        rows[row, _OFFSET:] = (file.offset, file.stored_size, file.original_size)
    is_kept = np.ones(len(rows), dtype=bool)
    is_kept[list(deleted)] = False
    is_name_kept = np.ones(len(model.names), dtype=bool)
    is_name_kept[rows[~is_kept, _NAME]] = False
    # A name another row still uses stays.
    is_name_kept[rows[is_kept, _NAME]] = True
    rows = rows[is_kept]

    folders, names, new_index, added_names = _edited_names(model, is_name_kept, added)
    rows[:, _NAME] = new_index[rows[:, _NAME]]
    rows = _with_rows(rows, [
        (file.path_hash, folder, name, archive, file.offset, file.stored_size, file.original_size)
        for (archive, file), (folder, name) in zip(added, added_names)
    ])
    known = {row.paz_file_id for row in model.archives}
    table = [archives.get(row.paz_file_id, row) for row in model.archives]
    table.extend(row for number, row in sorted(archives.items()) if number not in known)
    return MetaModel(model.version, tuple(table), rows, folders, names)


def _edited_names(
    model: MetaModel, is_kept: npt.NDArray[np.bool_], added: Sequence[AddedFile]
) -> tuple[tuple[Folder, ...], tuple[bytes, ...], npt.NDArray[np.int64], list[tuple[int, int]]]:
    """The folders and names after the edit, old name index -> new one, and (folder, name) of each added file."""
    paths = [folder.path for folder in model.folders]
    folder_indexes = dict(model.folder_indexes)
    additions: dict[int, list[int]] = {}
    for position, (_archive, file) in enumerate(added):
        folder_path = split_path(file.path)[0]
        if folder_path not in folder_indexes:
            folder_indexes[folder_path] = len(paths)
            paths.append(folder_path)
        additions.setdefault(folder_indexes[folder_path], []).append(position)

    folders: list[Folder] = []
    names: list[bytes] = []
    new_index = np.zeros(len(model.names), dtype=np.int64)
    added_names: list[tuple[int, int]] = [(0, 0)] * len(added)
    for index, path in enumerate(paths):
        first = len(names)
        if index < len(model.folders):
            old = model.folders[index]
            span = slice(old.first_name, old.first_name + old.name_count)
            kept = is_kept[span]
            new_index[span] = first + np.cumsum(kept) - 1
            old_names = model.names[span]
            names.extend(old_names if kept.all() else (name for name, keep in zip(old_names, kept) if keep))
        for position in additions.get(index, ()):
            added_names[position] = (index, len(names))
            names.append(split_path(added[position][1].path)[1])
        folders.append(Folder(path, first, len(names) - first))
    return tuple(folders), tuple(names), new_index, added_names


def _with_rows(rows: Rows, new: Sequence[tuple[int, ...]]) -> Rows:
    """`rows` with `new` rows at their hash positions, at the end when `rows` are not in hash order."""
    if not new:
        return rows
    added = np.array(sorted(new), dtype=np.uint32)
    hashes = rows[:, _HASH]
    is_sorted = bool(np.all(hashes[:-1] <= hashes[1:]))
    positions = np.searchsorted(hashes, added[:, _HASH], side="right") if is_sorted else np.full(len(added), len(rows))
    return np.insert(rows, positions, added, axis=0)


def _folders(block: bytes, path: Path) -> tuple[Folder, ...]:
    folders: list[Folder] = []
    offset = 0
    end_of_records = len(block.rstrip(b"\x00"))
    expected = 0
    while offset < end_of_records:
        first, count = _FOLDER_HEAD.unpack_from(block, offset)
        end = block.index(b"\x00", offset + _FOLDER_HEAD.size)
        if first != expected:
            raise ValueError(f"The names of folder {len(folders)} do not follow the folder before it in {path}")
        folders.append(Folder(block[offset + _FOLDER_HEAD.size : end], first, count))
        expected = first + count
        offset = end + 1
    return tuple(folders)


def _encrypted_block(block: bytes) -> bytes:
    encrypted = ice_encrypt_bytes(block)
    return _COUNT.pack(len(encrypted)) + encrypted


def checked_new_path(path: str) -> bytes:
    """The stored bytes of a path to add; raises WriterError for one an archive cannot hold."""
    folder, _, name = path.rpartition("/")
    if not folder or not name or "\x00" in path or _REPLACEMENT in path:
        raise WriterError("badPath", path=path)
    return path.encode("utf-8")
