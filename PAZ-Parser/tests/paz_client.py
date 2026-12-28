"""A small PAZ client for the writer tests, laid out as an official one and built without the writer's code."""
from __future__ import annotations

import struct
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path

from paz.bdo_checksum import pa_checksum_python
from paz.bdo_ice import BDO_ICE_KEY, IceCipher

VERSION = 1784
_CIPHER = IceCipher(BDO_ICE_KEY)


@dataclass(frozen=True)
class _Row:
    path: str
    archive: int
    offset: int
    stored: int
    original: int

    @property
    def hash(self) -> int:
        return pa_checksum_python(self.path.encode())


# Archive number -> the files in it, in row order.
ARCHIVES: Mapping[int, Mapping[str, bytes]] = {
    1: {
        "gamecommondata/binary/buff.dbss": b"buff rows" * 5,
        "gamecommondata/binary/title.bss": b"PABR title rows",
        "character/bonecontrol.xml": b"<bones/>",
    },
    2: {
        "gamecommondata/binary/item.dbss": bytes(range(200)),
        "gamecommondata/binary/empty.xml": b"",
    },
    3: {"ui_texture/icon.dds": b"DDS " + bytes(64)},
}


def _padded(data: bytes) -> bytes:
    return data + b"\x00" * (-len(data) % 8)


def _stored(path: str, data: bytes) -> bytes:
    if path.endswith(".dbss") or not data:
        return data
    return _CIPHER.encrypt(_padded(struct.pack("<BII", 0x6E, len(data) + 9, len(data)) + data))


def _archive(number: int, files: Mapping[str, bytes]) -> tuple[bytes, list[_Row]]:
    strings: list[str] = []
    indexes: list[tuple[int, int]] = []
    for path in files:
        folder, name = path[: path.rfind("/") + 1], path[path.rfind("/") + 1 :]
        for text in (folder, name):
            if text not in strings:
                strings.append(text)
        indexes.append((strings.index(folder), strings.index(name)))
    block = _CIPHER.encrypt(_padded(b"".join(text.encode() + b"\x00" for text in strings)))
    offset = 12 + 24 * len(files) + len(block)
    rows: list[_Row] = []
    payloads = b""
    for path, data in files.items():
        stored = _stored(path, data)
        rows.append(_Row(path, number, offset + len(payloads), len(stored), len(data)))
        payloads += stored
    table = b"".join(struct.pack("<6I", row.hash, *index, row.offset, row.stored, row.original) for row, index in zip(rows, indexes))
    body = struct.pack("<II", len(files), len(block)) + table + block + payloads
    return struct.pack("<I", pa_checksum_python(body)) + body, rows


def _meta(version: int, archives: Mapping[int, bytes], rows: Sequence[_Row]) -> bytes:
    folders: dict[str, list[str]] = {}
    for row in rows:
        cut = row.path.rfind("/") + 1
        folders.setdefault(row.path[:cut], []).append(row.path[cut:])
    order = [folder + name for folder, names in folders.items() for name in names]
    folder_block = b""
    first = 0
    for folder, names in folders.items():
        folder_block += struct.pack("<II", first, len(names)) + folder.encode() + b"\x00"
        first += len(names)
    name_block = b"".join(path[path.rfind("/") + 1 :].encode() + b"\x00" for path in order)
    folder_indexes = {folder: index for index, folder in enumerate(folders)}
    file_rows = b"".join(
        struct.pack("<7I", row.hash, folder_indexes[row.path[: row.path.rfind("/") + 1]], order.index(row.path),
                    row.archive, row.offset, row.stored, row.original)
        for row in sorted(rows, key=lambda row: row.hash)
    )
    blocks = b"".join(
        struct.pack("<I", len(block)) + _CIPHER.encrypt(block) for block in (_padded(folder_block), _padded(name_block))
    )
    table = b"".join(struct.pack("<III", number, *struct.unpack_from("<I", data), len(data)) for number, data in archives.items())
    return struct.pack("<II", version, len(archives)) + table + struct.pack("<I", len(rows)) + file_rows + blocks


def build_client(paz: Path, version: int = VERSION, archives: Mapping[int, Mapping[str, bytes]] = ARCHIVES) -> Path:
    """Write the client's archives and `.meta` into `paz`, a new folder; returns it."""
    paz.mkdir(parents=True)
    rows: list[_Row] = []
    written: dict[int, bytes] = {}
    for number, files in archives.items():
        written[number], archive_rows = _archive(number, files)
        rows.extend(archive_rows)
        (paz / f"PAD{number:05d}.PAZ").write_bytes(written[number])
    (paz / "pad00000.meta").write_bytes(_meta(version, written, rows))
    return paz


def client_files(paz: Path) -> dict[str, bytes]:
    """Every file of the PAZ folder itself, for comparing a client before and after."""
    return {path.name: path.read_bytes() for path in paz.iterdir() if path.is_file()}
