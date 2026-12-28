"""The u32 key lists of a `tutorial.bss` row."""

from __future__ import annotations

import struct

from _common.record_reader import RecordReader


_KEY_SIZE = 4


def read_keys(reader: RecordReader, count: int, what: str) -> list[int]:
    """`count` u32 keys. Raises ValueError, naming `what`, when they run past the rows."""
    if count * _KEY_SIZE > reader.remaining():
        raise ValueError(f"{what} count {count:,} at 0x{reader.pos - 8:X} runs past the rows")
    return list(reader.unpack(struct.Struct(f"<{count}I")))
