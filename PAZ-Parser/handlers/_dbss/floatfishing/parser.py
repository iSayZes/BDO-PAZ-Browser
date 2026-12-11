"""`floatfishing.dbss`: the fish drop groups of the floating fishing points.

    u32 count | count x 70-byte row:
    u16 fishing_group_key | 28 bytes | u32 drop_ids[5] | u32 drop_rates[5]

The five slots are treasure, rare, large, general and junk; a rate is on the
1,000,000 = 100% scale, `0` with an empty slot. That is Layout 2 (client
2726 on). Layout 1 (clients 1267 to 2717) stores the drop ids as u16, so a
row is 60 bytes. Nothing in the file names its layout, so it is read with
the first layout, in client order, whose rows end at the last byte.
`floatfishingoffset.dbss` (u32 count, then u16 key, u32 offset and u32 size
per row) points at the row start. Layouts in
docs/file-formats/dbss/floatfishing_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, client_order
from _common.counted_rows import counted_row_values
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows


FILE_NAME = "floatfishing.dbss"
OFFSET_FILE = "floatfishingoffset.dbss"
KEY_FIELD = "fishing_group_key"
DROP_SLOT_COUNT = 5



@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    row: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2726 widened drop_ids from u16 to u32.
LAYOUTS = (
    RowLayout(2, struct.Struct(f"<H28s{DROP_SLOT_COUNT}I{DROP_SLOT_COUNT}I"), (ClientRange(2726),)),
    RowLayout(1, struct.Struct(f"<H28s{DROP_SLOT_COUNT}H{DROP_SLOT_COUNT}I"), (ClientRange(1267, 2717),)),
)


def _record(values: tuple) -> dict:
    key, unknown_02, *drops = values
    return {
        KEY_FIELD: key,
        "unknown_02": unknown_02.hex(),
        "drop_ids": list(drops[:DROP_SLOT_COUNT]),
        "drop_rates": list(drops[DROP_SLOT_COUNT:]),
    }


def parse_floatfishing_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order)
    whose rows fill the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return [_record(values) for values in counted_row_values(data, layout.row, FILE_NAME)]
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{FILE_NAME} fits no known layout ({'; '.join(breaks)})")


def parse_floatfishingoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row. Raises ValueError on a count the file cannot hold."""
    return parse_bare_offset_rows(data)
