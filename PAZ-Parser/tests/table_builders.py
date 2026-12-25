"""Builds small `.bss` / `.dbss` files, for tables of older clients that have no live fixture."""
from __future__ import annotations

import struct
from collections.abc import Sequence
from pathlib import Path

from bdo_models import PazEntry
from bdo_preview import PreviewHandler, get_handler


def binary_entry(file_name: str) -> PazEntry:
    """The entry of a `gamecommondata/binary` file, for a handler call without an archive."""
    return PazEntry("", f"gamecommondata/binary/{file_name}", 0, 0, 0, 0, 0)


def registered_handler(file_name: str) -> PreviewHandler:
    """The handler the preview uses for `file_name`, with English labels."""
    handler = get_handler(file_name, Path(file_name).suffix)
    handler.lang = "en"
    return handler


def file_records(file_name: str, data: bytes, companions: dict[str, bytes] | None = None) -> list[dict]:
    """The records the handler of `file_name` reads from `data`."""
    return registered_handler(file_name).get_records(data, binary_entry(file_name), companions or {})


def file_html(file_name: str, records: list[dict]) -> str:
    """One page with every record, as the handler of `file_name` draws it."""
    return registered_handler(file_name).render_records_page(records, 0, len(records))


def str8(text: str) -> bytes:
    """A u64 count, then ASCII bytes."""
    return struct.pack("<Q", len(text)) + text.encode("ascii")


def str16(text: str) -> bytes:
    """A u64 count, then UTF-16LE code units."""
    raw = text.encode("utf-16-le")
    return struct.pack("<Q", len(raw) // 2) + raw


def counted_file(rows: Sequence[bytes]) -> bytes:
    """A u32 row count and the rows, with no magic."""
    return struct.pack("<I", len(rows)) + b"".join(rows)


def pabr_file(body: bytes, strings: Sequence[str] = ()) -> bytes:
    """The PABR magic, `body`, the string table (UTF-16LE) and the trailer."""
    encoded = [text.encode("utf-16-le") for text in strings]
    table = struct.pack("<I", len(encoded)) + b"".join(struct.pack("<BI", 1, len(raw)) + raw for raw in encoded)
    head = b"PABR" + body
    return head + table + struct.pack("<II", len(head), 0)


def offset_rows(keys: Sequence[bytes], rows: Sequence[bytes]) -> list[bytes]:
    """One index row (key, u32 offset, u32 size) per row of a `counted_file()`."""
    index, at = [], struct.calcsize("<I")
    for key, row in zip(keys, rows, strict=True):
        index.append(key + struct.pack("<II", at, len(row)))
        at += len(row)
    return index
