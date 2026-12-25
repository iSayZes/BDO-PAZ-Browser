"""Builds small PABR files for tables no live fixture covers."""
from __future__ import annotations

import struct
from collections.abc import Sequence


_MAGIC = b"PABR"


def pabr_file(values: bytes, strings: Sequence[str] = ()) -> bytes:
    """The magic, `values` from +0x04 on, a UTF-8 string table and the trailer that points at it."""
    encoded = [text.encode("utf-8") for text in strings]
    table = struct.pack("<I", len(encoded)) + b"".join(struct.pack("<BI", 0, len(text)) + text for text in encoded)
    return _MAGIC + values + table + struct.pack("<II", len(_MAGIC) + len(values), 0)
