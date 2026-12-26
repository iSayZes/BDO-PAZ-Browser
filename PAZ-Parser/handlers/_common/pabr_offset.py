"""Offset companions: a row count, then [id][u32 offset][u32 size] rows.

Most `*offset.dbss` companions share one layout: ASCII `PABR`, a u32 row count,
`count` rows of [u16 id][u32 offset][u32 size], then a 12-byte trailer. Some,
such as `mentalcardoffset.dbss`, store a u32 ID
instead (`parse_pabr_u32_offset_rows`), and `vehicleskilloffset.dbss` a u8 ID
(`parse_pabr_u8_offset_rows`). A few, such as `petexpoffset.dbss`,
store the u16 layout with no magic and no trailer, and `dialogtextoffset.dbss`
the u32 layout that way (`parse_bare_u32_offset_rows`),
`pcgrowthoffset.dbss` a u8 ID that way (`parse_bare_u8_offset_rows`) and
`enchantfailcountexpstaticstatusoffset.dbss` a u64 ID (`parse_bare_u64_offset_rows`). Whether `offset`
points at an inline copy of the ID or just past it differs per table, so
callers interpret the offset themselves.

Client 3561 widened the character key to a u32, in the tables and in their
companions. `parse_pabr_offset_rows` and `parse_bare_offset_rows` read both
widths: the row count and the file size only fit one of them.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32


PABR_MAGIC = b"PABR"

_COUNT_SIZE = 4
# The empty string table and the trailer after the rows of a PABR companion.
PABR_TAIL_SIZE = 12
_ROW = struct.Struct("<HII")
_U32_ROW = struct.Struct("<III")
_U8_ROW = struct.Struct("<BII")
_U64_ROW = struct.Struct("<QII")


@dataclass(frozen=True)
class PabrOffsetRow:
    entry_id: int
    offset: int
    size: int


def parse_pabr_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Return every index row of a `PABR` offset table keyed by a u16 ID, or a u32 one from client 3561 on.

    Raises ValueError on a missing magic or a count the file cannot hold.
    """
    return _parse_pabr_rows(data, _keyed_row(data, len(PABR_MAGIC), PABR_TAIL_SIZE))


def parse_pabr_u32_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Return every index row of a `PABR` offset table keyed by a u32 ID.

    Raises ValueError on a missing magic or a count the file cannot hold.
    """
    return _parse_pabr_rows(data, _U32_ROW)


def parse_pabr_u8_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Return every index row of a `PABR` offset table keyed by a u8 ID.

    Raises ValueError on a missing magic or a count the file cannot hold.
    """
    return _parse_pabr_rows(data, _U8_ROW)


def parse_bare_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Return every index row of a bare offset table keyed by a u16 ID, or a u32 one from client 3561 on.

    Raises ValueError on a count the file cannot hold.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError("offset table is too short to hold its row count")

    return _parse_rows(data, 0, _keyed_row(data, 0, tail_size=0))


def parse_bare_u32_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Return every index row of a bare offset table keyed by a u32 ID.

    Raises ValueError on a count the file cannot hold.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError("offset table is too short to hold its row count")

    return _parse_rows(data, 0, _U32_ROW)


def parse_bare_u8_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Return every index row of a bare offset table keyed by a u8 ID.

    Raises ValueError on a count the file cannot hold.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError("offset table is too short to hold its row count")

    return _parse_rows(data, 0, _U8_ROW)


def parse_bare_u64_offset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Return every index row of a bare offset table keyed by a u64 ID.

    Raises ValueError on a count the file cannot hold.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError("offset table is too short to hold its row count")

    return _parse_rows(data, 0, _U64_ROW)


def _keyed_row(data: bytes, count_at: int, tail_size: int) -> struct.Struct:
    """The u32-keyed row when the file is exactly that many of them, else the u16-keyed one."""
    rows_start = count_at + _COUNT_SIZE
    if len(data) < rows_start:
        return _ROW
    is_u32_keyed = rows_start + u32(data, count_at) * _U32_ROW.size + tail_size == len(data)
    return _U32_ROW if is_u32_keyed else _ROW


def _parse_pabr_rows(data: bytes, row: struct.Struct) -> list[PabrOffsetRow]:
    if len(data) < len(PABR_MAGIC) + _COUNT_SIZE or data[:4] != PABR_MAGIC:
        raise ValueError("offset table does not start with PABR magic")

    return _parse_rows(data, len(PABR_MAGIC), row)


def _parse_rows(data: bytes, count_at: int, row: struct.Struct) -> list[PabrOffsetRow]:
    count = u32(data, count_at)
    rows_start = count_at + _COUNT_SIZE
    rows_end = rows_start + count * row.size
    if rows_end > len(data):
        raise ValueError(
            f"offset table declares {count:,} rows but only has room for "
            f"{(len(data) - rows_start) // row.size:,}"
        )

    return [
        PabrOffsetRow(entry_id, offset, size)
        for entry_id, offset, size in row.iter_unpack(data[rows_start:rows_end])
    ]


def key_prefix_size(rows: list[PabrOffsetRow], header_size: int) -> int:
    """Bytes between a table's header and its first indexed payload: the key prefix, `0` when it has none."""
    return min((row.offset for row in rows), default=header_size) - header_size


def check_payloads_fill_file(
    rows: list[PabrOffsetRow], data: bytes, file_name: str, *, header_size: int, prefix_size: int
) -> None:
    """Raise ValueError unless a header and the indexed payloads, each after its key prefix, add up to the file.

    Tells apart two layouts that differ only in the header or the key prefix.
    """
    expected = header_size + sum(prefix_size + row.size for row in rows)
    if len(data) != expected:
        raise ValueError(f"{file_name} is {len(data):,} bytes, {len(rows):,} indexed payloads need {expected:,}")
