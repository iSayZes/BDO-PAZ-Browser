"""Writes one archive: checksum, header, then kept and new payloads.

`_bdo_native.splice_archive` (Rust) does it when it is installed, else
`splice_python`, the reference.
"""

from __future__ import annotations

import os
import struct
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from paz import native_backend
from paz.bdo_checksum import pa_checksum

_CHECKSUM = struct.Struct("<I")

# New bytes, or the (offset, length) of a run kept from the source archive.
Part = bytes | tuple[int, int]


@dataclass(frozen=True)
class WrittenArchive:
    checksum: int
    size: int


def splice_archive(source: Path, target: Path, head: bytes, parts: Sequence[Part]) -> WrittenArchive:
    """Write `head` and `parts` to `target` behind their checksum, flushed to the disk."""
    if native_backend.SPLICE_ARCHIVE is not None:
        return WrittenArchive(*native_backend.SPLICE_ARCHIVE(str(source), str(target), head, parts))
    return splice_python(source, target, head, parts)


def splice_python(source: Path, target: Path, head: bytes, parts: Sequence[Part]) -> WrittenArchive:
    body = bytearray(head)
    kept = [part for part in parts if not isinstance(part, bytes)]
    if kept:
        with source.open("rb") as file:
            for part in parts:
                body += part if isinstance(part, bytes) else _read_run(file, source, *part)
    else:
        for part in parts:
            assert isinstance(part, bytes)
            body += part
    checksum = pa_checksum(body)
    write_flushed(target, _CHECKSUM.pack(checksum) + bytes(body))
    return WrittenArchive(checksum, _CHECKSUM.size + len(body))


def write_flushed(target: Path, data: bytes) -> None:
    """Write `data` to `target` and wait until the disk has it."""
    with target.open("wb") as file:
        file.write(data)
        file.flush()
        os.fsync(file.fileno())


def _read_run(file, source: Path, offset: int, length: int) -> bytes:
    file.seek(offset)
    data = file.read(length)
    if len(data) != length:
        raise OSError(f"{source} ends inside the payloads at {offset:#x}")
    return data
