"""`hardcorecharacterstatstaticstatus.bss`: the stat body per class type.

    PABR | row* | string table | u32 string_table_start | u32 0
    row = u8 class_type | 4 zero bytes | stat body | attack and defense stats

There is no row count: the rows fill the space up to the string table. The
stat body is the one of `experience.bss` level records
(`_common/stat_body.py`), and the layouts differ in its size. Layout 1
(clients 2834 to 2907) also has a u32 damage rate at the end of the row.
Layouts in docs/file-formats/bss/hardcorecharacterstatstaticstatus_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import checked_string_table_start
from _common.record_reader import RecordReader
from _common.stat_body import (
    STAT_BODY_1064,
    STAT_BODY_2919,
    STAT_BODY_3030,
    STAT_BODY_3326,
    STAT_BODY_3561,
    StatBody,
)


FILE_NAME = "hardcorecharacterstatstaticstatus.bss"
FIRST_ROW = 0x04
# class_type, then a u32 that is 0 on every row.
_HEAD = struct.Struct("<B4x")
# Attacks and defenses, 0 on every row, then in Layout 1 the damage rate.
_ATTACK_SIZE = 72
_DAMAGE_RATE_SIZE = 4


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    body: StatBody
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    tail_size: int = _ATTACK_SIZE

    @property
    def row_size(self) -> int:
        return _HEAD.size + self.body.format.size + self.tail_size


# Newest first. The rows have no count: the class types, which count up from 0,
# tell the layouts apart when several row sizes fill the file.
LAYOUTS = (
    RowLayout(5, STAT_BODY_3561, (ClientRange(3561),)),
    RowLayout(4, STAT_BODY_3326, (ClientRange(3326, 3537),)),
    RowLayout(3, STAT_BODY_3030, (ClientRange(3030, 3321),)),
    RowLayout(2, STAT_BODY_2919, (ClientRange(2919, 3021),)),
    RowLayout(1, STAT_BODY_1064, (ClientRange(2834, 2907),), _ATTACK_SIZE + _DAMAGE_RATE_SIZE),
)


def parse_hardcore_stat_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout, in client order, that fits.

    Raises ValueError on a missing magic, or when under every layout the rows do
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
    reader = RecordReader(data, FIRST_ROW, rows_end, FILE_NAME)
    records: list[dict] = []
    while not reader.at_end():
        (class_type,) = reader.unpack(_HEAD)
        if class_type != len(records):
            raise ValueError(f"{FILE_NAME} row {len(records)} holds class type {class_type}")
        records.append({"class_type": class_type, **layout.body.read(reader)})
        reader.skip(layout.tail_size)
    return records
