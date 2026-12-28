"""Changes texts of a LOC file (`ads/languagedata_*.loc`): a u32 size and a zlib stream of records.

A record that is not changed is copied as it is. A key appears once in a file
and the records follow no order, so a new text goes to the end.
"""

from __future__ import annotations

import struct
import zlib
from collections.abc import Iterator, Mapping

from .errors import WriterError

# str_type, str_id1, str_id2, str_id3, str_id4
LocKey = tuple[int, int, int, int, int]

_SIZE = struct.Struct("<I")
_KEY = struct.Struct("<IIHBB")
_TEXT_START = _SIZE.size + _KEY.size
_TERMINATOR = b"\x00\x00\x00\x00"
# Level 3 packs the English file of client 1784 smaller than the official one in a third of level 6's time.
_COMPRESSION_LEVEL = 3


def read_stream(raw: bytes) -> bytes:
    """The record stream of a LOC file. Raises WriterError when it is not one."""
    try:
        stream = zlib.decompress(memoryview(raw)[_SIZE.size :])
        if len(stream) != _SIZE.unpack_from(raw)[0]:
            raise ValueError(f"the header gives another size than {len(stream)}")
    except (ValueError, struct.error, zlib.error) as ex:
        raise WriterError("badLoc", message=ex) from ex
    return stream


def edit_stream(stream: bytes, texts: Mapping[LocKey, str]) -> tuple[bytes, dict[LocKey, str | None]]:
    """`stream` with `texts` in it, and what each key held before (None for a new one)."""
    wanted = {_KEY.pack(*key): key for key in texts}
    before: dict[LocKey, str | None] = dict.fromkeys(texts)
    parts: list[bytes] = []
    kept = 0
    for packed, start, end in _records(stream):
        key = wanted.get(packed)
        if key is None:
            continue
        before[key] = _decode(stream[start + _TEXT_START : end - len(_TERMINATOR)])
        parts += (stream[kept:start], _record(packed, texts[key]))
        kept = end
    parts.append(stream[kept:])
    parts += (_record(packed, texts[key]) for packed, key in wanted.items() if before[key] is None)
    return b"".join(parts), before


def pack_stream(stream: bytes) -> bytes:
    """The LOC file that holds `stream`."""
    return _SIZE.pack(len(stream)) + zlib.compress(stream, _COMPRESSION_LEVEL)


def _records(stream: bytes) -> Iterator[tuple[bytes, int, int]]:
    """(packed key, start, end) of every record. Raises WriterError when the stream does not end with one."""
    read_length = _SIZE.unpack_from
    size = len(stream)
    start = 0
    while start + _TEXT_START <= size:
        end = start + _TEXT_START + 2 * read_length(stream, start)[0] + len(_TERMINATOR)
        yield stream[start + _SIZE.size : start + _TEXT_START], start, end
        start = end
    if start != size:
        raise WriterError("badLoc", message=f"the records end at {start:,} of {size:,} bytes")


def _record(packed_key: bytes, text: str) -> bytes:
    # A text the game stores with half a character pair has to survive the round trip.
    data = text.encode("utf-16-le", errors="surrogatepass")
    return _SIZE.pack(len(data) // 2) + packed_key + data + _TERMINATOR


def _decode(data: bytes) -> str:
    return data.decode("utf-16-le", errors="surrogatepass")
