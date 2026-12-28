"""Reads files as the client came with them, from the originals the writer keeps."""

from __future__ import annotations

from pathlib import Path

from bdo_models import PazEntry
from paz.bdo_paz_extract import trim_payload_padding
from paz.bdo_payload_reader import read_entry_payload

from .meta_model import MetaModel, parse_meta
from .mod_folder import ModFolder


class OriginalFiles:
    """The files of an edited client before its edits. Holds the original `.meta`, so make a new one after a write."""

    def __init__(self, paz: Path, meta_name: str) -> None:
        self._mod = ModFolder(paz)
        self._meta_path = self._mod.original / meta_name
        self._meta: MetaModel | None = None

    def read(self, path: str) -> bytes | None:
        """The original bytes of the file at the internal `path`; None when the client came without it."""
        meta = self._meta or parse_meta(self._meta_path.read_bytes(), self._meta_path)
        self._meta = meta
        stored = meta.stored_path(path)
        row = meta.find(stored) if stored is not None else None
        if row is None:
            return None
        archive, offset, stored_size, original_size = (int(value) for value in meta.rows[row, 3:])
        entry = PazEntry("", path, offset, stored_size, original_size, 0, 0)
        return trim_payload_padding(read_entry_payload(archive_file(self._mod, archive), entry), entry)


def archive_file(mod: ModFolder, number: int) -> Path:
    """The original archive `number`: the kept copy when a write replaced it, else the client's."""
    saved = archive_path(mod.original, number)
    return saved if saved.exists() else archive_path(mod.paz, number)


def archive_path(folder: Path, number: int) -> Path:
    """The archive in `folder`, in the letter case it has there; `PAD00001.PAZ` for a new one."""
    upper = folder / f"PAD{number:05d}.PAZ"
    lower = folder / upper.name.lower()
    return lower if lower.exists() and not upper.exists() else upper
