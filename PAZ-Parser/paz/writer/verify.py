"""Reads a staged write back with the app's own readers, before anything is moved into place."""

from __future__ import annotations

from collections.abc import Callable, Collection, Mapping
from pathlib import Path

from bdo_models import PazEntry
from paz.bdo_checksum import pa_checksum
from paz.bdo_meta_reader import read_bdo_meta, read_meta_entries
from paz.bdo_payload_reader import read_entry_payload
from paz.bdo_paz_reader import parse_paz_file

from .archive import read_archive_files
from .errors import WriterError

_CHECKSUM_SIZE = 4


def verify_staged(
    meta: Path,
    archives: Mapping[int, Path],
    original_archive: Callable[[int], Path],
    files: Mapping[str, bytes | Path],
    deleted: Collection[str],
) -> None:
    """Check the staged `.meta` and `archives`; raises WriterError on the first difference.

    Each archive's checksum and size are those in the `.meta`, its header lists
    the files the `.meta` gives it, every edited file reads back as `files`
    holds it, every other payload equals the original's, and no deleted file is left.
    """
    by_archive: dict[str, list[PazEntry]] = {path.name.lower(): [] for path in archives.values()}
    gone = set(deleted)
    for entry in read_meta_entries(meta):
        if entry.internal_path in gone:
            raise WriterError("verifyFailed", what=entry.internal_path)
        if entry.archive_name in by_archive:
            by_archive[entry.archive_name].append(entry)
    tables = {table.paz_file_id: table for table in read_bdo_meta(meta).paz_files}
    for number, path in archives.items():
        data = path.read_bytes()
        table = tables.get(number)
        if table is None or table.size != len(data) or table.crc != pa_checksum(memoryview(data)[_CHECKSUM_SIZE:]):
            raise WriterError("verifyFailed", what=path.name)
        _verify_archive(path, data, by_archive[path.name.lower()], original_archive(number), files)


def _verify_archive(
    path: Path, data: bytes, entries: list[PazEntry], original: Path, files: Mapping[str, bytes | Path]
) -> None:
    listed = {entry._replace(archive_name=path.name.lower()) for entry in parse_paz_file(path)}
    # A repacked client's headers may list leftovers its `.meta` does not name.
    if not set(entries) <= listed:
        raise WriterError("verifyFailed", what=path.name)
    source = original.read_bytes() if original.exists() else b""
    kept = {(file.path, file.original_size): file for file in read_archive_files(original)} if source else {}
    for file in read_archive_files(path):
        name = file.path.decode("utf-8", errors="replace")
        if name in files:
            content = files[name]
            expected = content if isinstance(content, bytes) else content.read_bytes()
            entry = PazEntry(path.name, name, file.offset, file.stored_size, file.original_size, 0, 0)
            if read_entry_payload(path, entry) != expected:
                raise WriterError("verifyFailed", what=name)
            continue
        old = kept.get((file.path, file.original_size))
        if old is None or source[old.offset : old.offset + old.stored_size] != data[file.offset : file.offset + file.stored_size]:
            raise WriterError("verifyFailed", what=name)
