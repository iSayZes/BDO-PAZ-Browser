"""`enchantfailcountexpstaticstatus.dbss`: the EXP each enhancement fail stack needs.

    u32 count | count x (u64 stack | u64 stack_exp), ending at EOF

Layout 1 in docs/file-formats/bss/enchantfailcountexpstaticstatus_bss.md. The
`.bss` that replaced the file (Layout 2) holds other values and has its own
parser in `_bss/enchantfailcountexpstaticstatus/`.
"""

from __future__ import annotations

import struct

from _common.counted_rows import read_counted_records
from _common.record_reader import RecordReader


FILE_NAME = "enchantfailcountexpstaticstatus.dbss"
KEY_FIELD = "stack"

_ROW = struct.Struct("<QQ")


def _read_row(reader: RecordReader) -> dict:
    stack, stack_exp = reader.unpack(_ROW)
    return {KEY_FIELD: stack, "stack_exp": stack_exp}


def parse_enchant_fail_count_exp_records(data: bytes) -> list[dict]:
    """Every row in file order. Raises ValueError when the rows do not end at EOF."""
    return read_counted_records(data, _read_row, FILE_NAME)
