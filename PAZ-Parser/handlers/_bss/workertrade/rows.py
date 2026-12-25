"""The framing that the four worker trade tables with rows share.

`workertradeitem.bss`, `workertradeevent.bss`, `workertradeeventnode.bss` and
`workertrademainnode.bss` changed together. Their rows hold the same fields in
the same order in both layouts:

    Layout 2 (client 805 on): PABR | u32 row_count | rows | string table | u32 table_start | u32 0
    Layout 1 (up to client 794): u32 row_count | rows

A text is a u32 index into the string table in Layout 2 and an inline str16 in
Layout 1. `workertradeeventnode.bss` has one more layout, a u32 event count,
and declares its own (`_bss/workertradeeventnode/parser.py`). The formats are docs/file-formats/bss/workertrade*_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass
from typing import TypeVar

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_rows_end, checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


_U32 = struct.Struct("<I")

Row = TypeVar("Row")


@dataclass(frozen=True)
class WorkerTradeLayout:
    """One documented framing. `number` is its Layout N in the docs."""

    number: int
    is_pabr: bool
    # Test clients this layout reads (the Versions tables, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


# Newest first.
LAYOUTS = (
    WorkerTradeLayout(2, True, (ClientRange(805),)),
    WorkerTradeLayout(1, False, (ClientRange(435, 794),)),
)


class WorkerTradeReader(RecordReader):
    """A `RecordReader` whose `label_text()` reads a text the way the layout stores it."""

    def __init__(self, data: bytes, start: int, end: int, label: str, strings: list[str] | None) -> None:
        super().__init__(data, start, end, label)
        self._strings = strings

    def label_text(self) -> str:
        """The text behind a string table index, or the inline str16 of a file with no string table."""
        if self._strings is None:
            return self.text(wide=True)
        (index,) = self.unpack(_U32)
        return string_at(self._strings, index)


def read_layout_rows(
    data: bytes, file_name: str, read_row: Callable[[WorkerTradeReader], Row], layout: WorkerTradeLayout
) -> list[Row]:
    """Every row in file order, read with the framing of `layout`.

    Raises ValueError on a bad magic, a row that runs past the rows, or rows
    that do not end where the string table or the file does.
    """
    end = checked_string_table_start(data, file_name) if layout.is_pabr else len(data)
    start = HEADER_SIZE if layout.is_pabr else _U32.size
    if len(data) < start:
        raise ValueError(f"{file_name} is too short to hold its row count")
    strings = read_string_table(data) if layout.is_pabr else None
    reader = WorkerTradeReader(data, start, end, file_name, strings)
    rows = [read_row(reader) for _ in range(u32(data, start - _U32.size))]
    if layout.is_pabr:
        check_rows_end(data, reader.pos, f"{file_name} rows")
    elif not reader.at_end():
        raise ValueError(f"{file_name} rows end at 0x{reader.pos:X}, the file at 0x{len(data):X}")
    return rows


def read_worker_trade_rows(
    data: bytes, file_name: str, read_row: Callable[[WorkerTradeReader], Row]
) -> list[Row]:
    """Every row in file order, read with the first layout (in client order) that fits the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(LAYOUTS, file_name, lambda layout: read_layout_rows(data, file_name, read_row, layout))
