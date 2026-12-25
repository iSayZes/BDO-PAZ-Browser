"""`hardcorecharacterstatstaticstatus.bss`: the stat body per class type.

    PABR | row* | string table | u32 string_table_start | u32 0
    row = u8 class_type | stat body

There is no row count: the rows fill the space up to the string table. The
stat body is the one of `experience.bss` level records (`_bss/experience/
stat_body.py`): 216 bytes in Layout 2 (client 3561 on), 200 bytes in Layout 1.
Layouts in docs/file-formats/bss/hardcorecharacterstatstaticstatus_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _bss.experience.stat_body import LAYOUT_2_STAT_BODY, STAT_BODY, stat_fields
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import checked_string_table_start


FILE_NAME = "hardcorecharacterstatstaticstatus.bss"
FIRST_ROW = 0x04
_CLASS_TYPE = struct.Struct("<B")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    body: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    @property
    def row_size(self) -> int:
        return _CLASS_TYPE.size + self.body.size


# Newest first. The rows have no count: the class types, which count up from 0,
# tell the layouts apart when both row sizes fill the file.
LAYOUTS = (
    RowLayout(2, STAT_BODY, (ClientRange(3561),)),
    RowLayout(1, LAYOUT_2_STAT_BODY, (ClientRange(3326, 3537),)),
)


def parse_hardcore_stat_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order, that fits.

    Raises ValueError on a missing magic, or when under both layouts the rows do
    not fill the space before the string table or a row's class type is not its
    index.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    rows_end = checked_string_table_start(data, FILE_NAME)
    if rows_end < FIRST_ROW or (rows_end - FIRST_ROW) % layout.row_size:
        raise ValueError(
            f"{FILE_NAME} string table starts at 0x{rows_end:X}, "
            f"not after whole {layout.row_size}-byte rows from 0x{FIRST_ROW:X}"
        )
    records: list[dict] = []
    for index, offset in enumerate(range(FIRST_ROW, rows_end, layout.row_size)):
        (class_type,) = _CLASS_TYPE.unpack_from(data, offset)
        if class_type != index:
            raise ValueError(f"{FILE_NAME} row {index} holds class type {class_type}")
        body = layout.body.unpack_from(data, offset + _CLASS_TYPE.size)
        records.append({"class_type": class_type, **stat_fields(body)})
    return records
