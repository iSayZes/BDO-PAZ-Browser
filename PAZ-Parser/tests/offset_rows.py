"""Checks that an `*offset.dbss` index points at every row of its table.

Fixed-row tables and their index are read independently: the parser walks
the rows from the count, the index lists key, offset and size per row.
`offset_row_problems()` checks that the two agree, so a test asserts both
readings at once without repeating the parser's walk.

`index_key()` reads the width of a character key off the index, for tables
whose key client 3561 widened.
"""
from __future__ import annotations

import struct
from collections.abc import Sequence

from _common.binary import u32
from _common.pabr_offset import PABR_MAGIC, PABR_TAIL_SIZE, PabrOffsetRow
from tests.case_input import CaseInput

_U16_KEY = struct.Struct("<H")
_U32_KEY = struct.Struct("<I")
_COUNT_SIZE = 4
# The u32 offset and u32 size after the key.
_OFFSET_AND_SIZE = 8


def index_key(index: bytes) -> struct.Struct:
    """The key of an `*offset.dbss` index, a u32 or a u16: the width whose rows fill the file."""
    is_pabr = index[: len(PABR_MAGIC)] == PABR_MAGIC
    count_at = len(PABR_MAGIC) if is_pabr else 0
    rows_size = len(index) - count_at - _COUNT_SIZE - (PABR_TAIL_SIZE if is_pabr else 0)
    for key in (_U32_KEY, _U16_KEY):
        if u32(index, count_at) * (key.size + _OFFSET_AND_SIZE) == rows_size:
            return key
    raise AssertionError(f"{u32(index, count_at):,} index rows do not fill {rows_size:,} bytes with a u32 or a u16 key")


def declared_index_rows(source: CaseInput) -> int:
    """The rows a bare index holds by its file size, in the key width that fits."""
    return (len(source.data) - _COUNT_SIZE) // (index_key(source.data).size + _OFFSET_AND_SIZE)


def offset_row_problems(
    data: bytes,
    rows: Sequence[PabrOffsetRow],
    key: struct.Struct,
    *,
    rows_start: int = 4,
    lead: int = 0,
    key_from_end: int = 0,
) -> list[str]:
    """What breaks the index: a row whose key differs from its index key, or rows that do not tile the file.

    The table's rows start at `rows_start`. Each index row points `lead`
    bytes into its row, past a key prefix that its size leaves out; `key` is
    read from the row start (`offset - lead`), or `key_from_end` bytes
    before the row end for a table that stores the key after its lists
    (`guildhouseinfo.dbss`).
    """
    problems = []
    expected_offset = rows_start + lead
    for row in sorted(rows, key=lambda row: row.offset):
        key_at = row.offset + row.size - key_from_end if key_from_end else row.offset - lead
        (row_key,) = key.unpack_from(data, key_at)
        if row_key != row.entry_id:
            problems.append(f"key {row.entry_id} points at a row with key {row_key} (0x{row.offset:X})")
        if row.offset != expected_offset:
            problems.append(f"key {row.entry_id} starts at 0x{row.offset:X}, expected 0x{expected_offset:X}")
        expected_offset = row.offset + row.size + lead
    if expected_offset - lead != len(data):
        problems.append(f"the rows end at 0x{expected_offset - lead:X}, the file at 0x{len(data):X}")
    return problems
