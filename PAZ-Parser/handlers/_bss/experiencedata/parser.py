"""`experiencedata.bss`: the first-experience triggers of the Black Spirit guide.

    PABR | u32 row_count | row_count x 17-byte row | String Table
    | u32 string_table_start | u32 0
    row: u32 once_condition | u32 constant_condition | u32 execute | u8 repeat
         | u32 delete_condition

The four scripts are indexes into the string table
(`_bss/sequence_scripts/reader.py`). That is Layout 2 (client 805 on). Layout 1
(clients 435 to 794) is the row count and the rows without the PABR frame, each
script a str16 in the row. Layouts in
docs/file-formats/bss/experiencedata_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable, Sequence

from _bss.sequence_scripts.reader import check_rows_end, open_table, read_string_refs
from _common.client_versions import parse_with_layouts
from _common.counted_rows import read_counted_records
from _common.pabr_frame import frame_layouts
from _common.record_reader import RecordReader


FILE_NAME = "experiencedata.bss"
# The script fields of a row, in file order around `repeat`.
HEAD_SCRIPTS = ("once_condition", "constant_condition", "execute")
TAIL_SCRIPTS = ("delete_condition",)

LAYOUTS = frame_layouts(first_client=435)

_REPEAT = struct.Struct("<B")

# Reads the scripts of the named fields, in file order.
_ScriptReader = Callable[[Sequence[str]], dict[str, str]]


def parse_experiencedata_records(data: bytes) -> list[dict]:
    """Every row in file order, its scripts resolved. `row` is the place in the file.

    Raises ValueError on a string index past the table, or when under neither
    layout the rows end where the string table or the file does.
    """
    rows = parse_with_layouts(
        LAYOUTS, FILE_NAME, lambda layout: _read_pabr_rows(data) if layout.is_pabr else _read_text_rows(data)
    )
    return [{"row": index, **row} for index, row in enumerate(rows)]


def _read_row(reader: RecordReader, read_scripts: _ScriptReader) -> dict:
    head = read_scripts(HEAD_SCRIPTS)
    (repeat,) = reader.unpack(_REPEAT)
    return {**head, "repeat": repeat, **read_scripts(TAIL_SCRIPTS)}


def _read_pabr_rows(data: bytes) -> list[dict]:
    table = open_table(data, FILE_NAME)

    def read_row(index: int) -> dict:
        label = f"{FILE_NAME} row {index}"
        return _read_row(table.reader, lambda fields: read_string_refs(table, fields, label))

    rows = [read_row(index) for index in range(table.row_count)]
    check_rows_end(table, FILE_NAME)
    return rows


def _read_text_rows(data: bytes) -> list[dict]:
    def read_row(reader: RecordReader) -> dict:
        return _read_row(reader, lambda fields: {field: reader.text(wide=True) for field in fields})

    return read_counted_records(data, read_row, FILE_NAME)
