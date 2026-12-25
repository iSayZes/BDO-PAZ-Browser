"""`fieldboss.dbss`: the character IDs listed as field bosses.

A u32 row count, then 37-byte rows with no `PABR` magic and no string
table: the key, a byte, the character ID, 12 zero bytes, a byte and 15 zero
bytes. That is Layout 3 (client 3561 on). Layout 2 (clients 2726 to 3537) has u16
keys, a 33-byte row. Layout 1 (clients 1636 to 2717) has them too and ends the
row with 13 zero bytes, so a row is 31 bytes. Nothing in the file
names its layout, so it is read with the first layout, in client order,
whose rows end at the last byte.
`fieldbossoffset.dbss` points at each row's first byte after the key.
Layouts in docs/file-formats/dbss/fieldboss_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import counted_row_values


FILE_NAME = "fieldboss.dbss"
OFFSET_FILE = "fieldbossoffset.dbss"


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # key, unknown_02, character_id, unknown_05, unknown_11, unknown_12
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3561 widened both keys to u32. Client 2726 grew unknown_12 from 13 to 15 zero bytes.
LAYOUTS = (
    RowLayout(3, struct.Struct("<IBI12xB15x"), (ClientRange(3561),)),
    RowLayout(2, struct.Struct("<HBH12xB15x"), (ClientRange(2726, 3537),)),
    RowLayout(1, struct.Struct("<HBH12xB13x"), (ClientRange(1636, 2717),)),
)


def _read_rows(data: bytes, layout: RowLayout) -> list[dict]:
    return [
        {
            "key": key,
            "character_id": character_id,
            "unknown_02": unknown_02,
            "unknown_11": unknown_11,
        }
        for key, unknown_02, character_id, unknown_11 in counted_row_values(data, layout.row, FILE_NAME)
    ]


def parse_fieldboss_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))
