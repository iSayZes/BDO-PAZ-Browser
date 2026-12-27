"""The two frames of the `.bss` tables that client 805 made PABR files.

    client 805 on     PABR | u32 row_count | rows | string table | u32 table_start | u32 0
    up to client 794  u32 row_count | rows

A table that changed in nothing else, or only in whether a text is an index
into the string table or stored in the row, has two layouts, which
`frame_layouts()` gives:

    LAYOUTS = frame_layouts(435)
    rows = parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: read_framed_records(data, read_row, FILE_NAME, layout.is_pabr))
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from _common.client_versions import ClientRange
from _common.counted_rows import read_counted_records
from _common.pabr_strings import read_pabr_records
from _common.record_reader import RecordReader

# The first test client with the PABR files, and the last one before it.
PABR_CLIENT = 805
LAST_BARE_CLIENT = 794


@dataclass(frozen=True)
class FrameLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    is_pabr: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]


def frame_layouts(first_client: int) -> tuple[FrameLayout, FrameLayout]:
    """Layout 2 with the PABR frame and Layout 1 without it, which `first_client` is the first to have."""
    return (
        FrameLayout(2, True, (ClientRange(PABR_CLIENT),)),
        FrameLayout(1, False, (ClientRange(first_client, LAST_BARE_CLIENT),)),
    )


def read_framed_records(
    data: bytes, read_row: Callable[[RecordReader], dict], file_name: str, is_pabr: bool
) -> list[dict]:
    """Every row in file order, each read by `read_row`, from a file with or without the PABR frame.

    Raises ValueError on a bad magic or trailer, a row that runs past the rows,
    or rows that do not end where the string table or the file does.
    """
    read_records = read_pabr_records if is_pabr else read_counted_records
    return read_records(data, read_row, file_name)
